"""Hugging Face Hub API -> raw/models.parquet, raw/variants.parquet, 20_model_inventory.csv.

What it does
  1. For every pipeline tag used by a v1 sub-area in config/taxonomy.yaml, list models by
     downloads (paged) and keep "original" repos above the thresholds in
     config/sources.yaml (hf_inventory). Quantized repackages, adapters and same-name
     re-uploads are dropped here; quantized repos come back in step 3 as variants.
  2. For each kept model, one detail call (`?blobs=true`) gives card metadata, license,
     safetensors parameter counts and file sizes. Text and VLM models also get
     config.json for the KV-cache inputs (layers, KV heads, head dim, context).
  3. For the top text/VLM originals, find quantized children through the Hub's
     `base_model:quantized:<id>` relation and record GGUF / MLX / AWQ / GPTQ / EXL2
     variants with file sizes and the quant type parsed from file or repo names.

Evidence: everything here is provider-declared Hub metadata = PUBLISHED (02_schema.md
deviation 4). The token is optional (HF_TOKEN); without it the anonymous tier is used.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict

import pandas as pd

from pipeline._env import get_key
from pipeline.atlas_file import present
from pipeline.classify import hub_params, settle_params
from pipeline.duplicates import KnownWeights, weight_files
from pipeline.helper_repos import helper_kind, refused
from pipeline.variant_match import helper_file, same_model
from pipeline.common import CURATED, KNOWLEDGE, RAW, ROOT, Http, edge_cfg, load_config, load_yaml, log, sub_areas, today, write_json

HF = "https://huggingface.co"

QUANT_TAGS = {"gguf": "gguf", "awq": "awq", "gptq": "gptq", "mlx": "mlx", "exl2": "exl2",
              "bitsandbytes": "bnb", "4-bit": "bnb", "8-bit": "bnb", "hqq": "hqq"}

# llama.cpp file-name quant labels -> nominal bits per weight.
GGUF_BITS = {
    "IQ1_S": 1.56, "IQ1_M": 1.75, "TQ1_0": 1.69, "TQ2_0": 2.06,
    "IQ2_XXS": 2.06, "IQ2_XS": 2.31, "IQ2_S": 2.5, "IQ2_M": 2.7, "Q2_K": 2.63, "Q2_K_S": 2.6,
    "Q2_K_L": 2.63, "IQ3_XXS": 3.06, "IQ3_XS": 3.3, "IQ3_S": 3.44, "IQ3_M": 3.66,
    "Q3_K_S": 3.5, "Q3_K_M": 3.91, "Q3_K_L": 4.27, "Q3_K_XL": 4.27, "IQ4_XS": 4.25,
    "IQ4_NL": 4.5, "Q4_0": 4.5, "Q4_1": 5.0, "Q4_K_S": 4.58, "Q4_K_M": 4.89, "Q4_K_L": 4.89,
    "Q5_0": 5.5, "Q5_1": 6.0, "Q5_K_S": 5.54, "Q5_K_M": 5.69, "Q5_K_L": 5.69, "Q6_K": 6.56,
    "Q6_K_L": 6.56, "Q8_0": 8.5, "F16": 16, "BF16": 16, "F32": 32,
}
GGUF_RE = re.compile(r"(?<![A-Z0-9])(I?Q[1-8]_(?:K_[SMLX]+|K|[01]|XXS|XS|NL|S|M)|TQ[12]_0|BF16|F16|F32)"
                     r"(?![A-Z0-9])", re.I)
SHARD_RE = re.compile(r"-(\d{5})-of-(\d{5})\.gguf$")
DTYPE_BYTES = {"F64": 8, "F32": 4, "BF16": 2, "F16": 2, "F8_E4M3": 1, "F8_E5M2": 1, "I64": 8,
               "I32": 4, "I16": 2, "I8": 1, "U8": 1, "BOOL": 1}
WEIGHT_EXT = (".safetensors", ".bin", ".pt", ".pth", ".pth.tar", ".ckpt", ".gguf", ".onnx", ".npz")


def hf_list(http: Http, params: dict, max_items: int) -> list[dict]:
    """Page through /api/models (cursor pagination via the Link header is not exposed
    by Http, so we page with a growing limit cap: the API returns <=1000 per call)."""
    out: list[dict] = []
    page_size = min(1000, max_items)
    p = {**params, "limit": page_size, "full": "true", "config": "false"}
    data = http.get_json(f"{HF}/api/models", params=p) or []
    out.extend(data)
    return out[:max_items]


QUANT_NAME = ("-gguf", "-awq", "-gptq", "-mlx", "-exl2", "-4bit", "-8bit", "-bnb", "-fp8", "-int4",
              "-int8", "-w4a16", "-w8a8", "-nvfp4", "-fp4", "-quantized")


def released_low_precision(m: dict, tags: set[str]) -> bool:
    """An original whose publisher released the weights in FP8 / MXFP4 / INT4 (openai/gpt-oss-120b,
    deepseek-ai/DeepSeek-V4-Flash). The Hub tags such repos "8-bit" or "4-bit" exactly like a
    repackage, so until 2026-12-22 they never entered the catalog. Told apart by: no repackaging
    toolkit tag, no declared quantization parent, and no base model from another publisher."""
    if not tags & {"8-bit", "4-bit"} or tags & (set(QUANT_TAGS) - {"8-bit", "4-bit"}):
        return False
    if any(t.startswith("base_model:quantized:") for t in tags):
        return False
    author = m["id"].split("/")[0].lower()
    parents = [t.split(":")[-1] for t in tags if t.startswith("base_model:")]
    return "safetensors" in tags and all(p.split("/")[0] == author for p in parents)


def is_quantized_repo(m: dict) -> str | None:
    """Quant method of a repackaged checkpoint, None for an original.

    Two false positives seen in the catalog recall sweep (2026-12-09) are let through: an original
    that also ships a GGUF file next to its safetensors (TinyLlama-1.1B-Chat-v0.6), and an original
    whose card declares its base as "quantized" by mistake (SmolLM2-*-Instruct, SmolVLM2-*-Video):
    full safetensors weights, no other quant tag and no quant token in the name."""
    tags = {t.lower() for t in m.get("tags", [])}
    name = m["id"].split("/")[-1].lower()
    for k in QUANT_NAME:
        if k in name:
            return k.strip("-").replace("4bit", "bnb").replace("8bit", "bnb")
    hits = [v for k, v in QUANT_TAGS.items() if k in tags]
    full_weights = "safetensors" in tags and not tags & {"compressed-tensors", "fp8", "8-bit", "4-bit"}
    if released_low_precision(m, tags):
        return None
    if hits and not (set(hits) == {"gguf"} and full_weights):
        return hits[0]
    if any(t.startswith("base_model:quantized:") for t in tags) and not full_weights:
        return "other"
    return None


KV_FETCH_TAGS = ("text-generation", "image-text-to-text", "any-to-any", "summarization", "text2text-generation",
                 "video-text-to-text", "audio-text-to-text")


def infer_pipeline_tag(tags: list[str], cfgj: dict | None) -> str | None:
    """Pipeline tag for a repo that has none on the Hub (mistralai/Mistral-7B-v0.3, zai-org/chatglm3-6b,
    google/flan-t5-*): from its task tags, else from config.json architectures. Text-only guesses;
    anything else stays untagged (classify drops it) unless curated/model_overrides.yaml sets it."""
    tl = {t.lower() for t in tags}
    for t in ("text-generation", "text2text-generation", "image-text-to-text", "summarization"):
        if t in tl:
            return t
    archs = [str(a) for a in ((cfgj or {}).get("architectures") or [])]
    if any(a.endswith(("VLForConditionalGeneration", "ForVision2Seq", "ForImageTextToText")) for a in archs):
        return "image-text-to-text"
    if any("Audio" in a and a.endswith(("ForConditionalGeneration", "ForCausalLM")) for a in archs):
        return "audio-text-to-text"
    if any(a.endswith("ForCausalLM") or a.startswith(("ChatGLM", "GLM")) for a in archs):
        return "text-generation"
    if any(a.startswith(("T5", "MT5", "UMT5", "Bart")) and a.endswith("ForConditionalGeneration") for a in archs):
        return "text2text-generation"
    if (cfgj or {}).get("model_type") in ("chatglm", "glm", "glm4"):
        return "text-generation"
    return None


def is_adapter(m: dict) -> bool:
    tags = {t.lower() for t in m.get("tags", [])}
    return any(t.startswith("base_model:adapter:") for t in tags) or "peft" in tags or "lora" in tags


def base_models(m: dict) -> dict[str, list[str]]:
    """relation -> [base ids] from base_model:<relation>:<id> tags."""
    rel: dict[str, list[str]] = defaultdict(list)
    for t in m.get("tags", []):
        parts = t.split(":", 2)
        if len(parts) == 3 and parts[0] == "base_model":
            rel[parts[1]].append(parts[2])
    return rel


def is_reupload(m: dict) -> bool:
    """A 'finetune' whose repo name equals its base's name is a mirror (e.g. unsloth/X of org/X)."""
    name = m["id"].split("/")[-1].lower()
    for rel, ids in base_models(m).items():
        if rel in ("finetune", "merge"):
            continue
        for b in ids:
            if b.split("/")[-1].lower() == name and b.lower() != m["id"].lower():
                return True
    # Plain re-uploads sometimes only declare cardData.base_model.
    for rel in ("finetune",):
        for b in base_models(m).get(rel, []):
            if b.split("/")[-1].lower() == name and b.split("/")[0].lower() != m["id"].split("/")[0].lower():
                return True
    return False


def weight_bytes(siblings: list[dict], expected: int | None = None) -> int | None:
    comp = weight_bytes_by_component(siblings, expected)
    return sum(comp.values()) or None if comp else None


# Folders and files that are not part of one running copy of the model: training checkpoints and
# optimizer state, copies in another precision or for another runtime.
COPY_DIR = re.compile(
    r"(^|/)(checkpoints?([-_]\d+)?|(global_?)?(step|epoch|iter)s?[-_]?\d+(k|m|b)?|last-checkpoint|runs|logs|optimizer|training|"
    r"original|metal|fp16|fp32|bf16|float16|int8|int4|[348]-?bit|quantized|onnx\w*|openvino\w*|coreml|tflite|gguf|"
    r"mlx\w*|flax|tensorrt|ncnn|exl2|awq|gptq|unquantized)/", re.I)
STATE_FILE = re.compile(r"(^|/)(optimizer|scheduler|scaler|rng_state\w*|training_args|trainer_state|random_states\w*|\d-?gram|kenlm)"
                        r"[^/]*\.(bin|pt|pth|safetensors)$", re.I)


def weight_bytes_by_component(siblings: list[dict], expected: int | None = None) -> dict[str, int]:
    """One copy of the weights (_components). `expected` = bytes of the Hub's own tensor count: when the
    equal-size rule leaves less than that, the equal files were shards without an "-of-" name, so they count."""
    out = _components(siblings, True)
    if expected and sum(out.values()) < 0.8 * expected:
        out = _components(siblings, False)
    return out


def _components(siblings: list[dict], drop_equal: bool) -> dict[str, int]:
    """Weight bytes of ONE copy of the model, per top-level folder (a Diffusers pipeline's components:
    text_encoder, transformer/unet, vae, ...); "" for files at the repo root.

    Repos often hold more than one copy: training checkpoints in folders, .bin beside safetensors, a
    single file beside its shards, a precision copy. Counting them all gave 196 originals more than
    33 bits per weight (record audit, 2026-12-22)."""
    files = [(s["rfilename"], s.get("size") or 0) for s in siblings
             if s["rfilename"].lower().endswith(WEIGHT_EXT) and not STATE_FILE.search(s["rfilename"])]
    if not files:
        return {}
    pipeline = any(s["rfilename"] == "model_index.json" for s in siblings)
    if pipeline:   # components are the root folders; a nested pipeline is another version
        files = [(f, sz) for f, sz in files if f.count("/") == 1] or files
    main = [(f, sz) for f, sz in files if not COPY_DIR.search(f)]
    loadable = [sz for f, sz in main if not f.lower().endswith((".onnx", ".gguf"))]
    copies = [(f, sz) for f, sz in files if COPY_DIR.search(f)]
    if copies and max(sz for _, sz in copies) > 3 * sum(loadable):
        # the weights themselves sit in a folder such as checkpoints/ beside small parts
        groups: dict[str, list[tuple[str, int]]] = defaultdict(list)
        for f, sz in copies:
            groups[f.rsplit("/", 1)[0]].append((f, sz))
        files = main + one_copy(max(groups.values(), key=lambda g: sum(sz for _, sz in g)), drop_equal)
    else:
        files = main
    # Prefer one serialization: safetensors over bin/pt; skip onnx/gguf copies.
    has_st = any(f.lower().endswith(".safetensors") for f, _ in files)
    by_dir: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for f, sz in files:
        low = f.lower()
        if low.endswith((".onnx", ".gguf")) or (has_st and not low.endswith(".safetensors")):
            continue
        by_dir[f.rsplit("/", 1)[0] if "/" in f else ""].append((f, sz))
    out: dict[str, int] = {}
    for d, fl in by_dir.items():
        top = d.split("/")[0] if d else ""
        out[top] = out.get(top, 0) + sum(sz for _, sz in one_copy(fl, drop_equal))
    root = out.get("", 0)
    for k in sorted(out, reverse=True):
        same = [o for o in out if o != k and 0.95 * out[o] <= out[k] <= 1.05 * out[o] and not NOISE.search(k)]
        if (k and root and "" in same                                         # the root files again
                or any(re.match(re.escape(o) + r"_[a-z]", k) for o in same if o)      # transformer_ode, _init, _full
                or (same and not root and not pipeline)):                     # peer folders: releases of one model
            del out[k]
    return {k: v for k, v in out.items() if v}


NOISE = re.compile(r"(high|low)[-_]?noise", re.I)   # Wan 2.2 needs both of its equally large experts


def one_copy(files: list[tuple[str, int]], drop_equal: bool = True) -> list[tuple[str, int]]:
    """The files of one folder without its other copies: fp16 beside fp32, EMA beside non-EMA, a single file
    beside its shards, and further checkpoints as large as the main file."""
    fp16 = [x for x in files if re.search(r"[._-]fp16[.-]", x[0])]
    chosen = fp16 or [x for x in files if not re.search(r"[._-]fp32[.-]", x[0])] or files
    chosen = [x for x in chosen if "non_ema" not in x[0]] or chosen
    if any("-of-" in f for f, _ in chosen):
        return [x for x in chosen if "-of-" in x[0]]
    standard = re.compile(r"(^|/)(model|pytorch_model|diffusion_pytorch_model)(\.fp16)?\.(safetensors|bin)$")
    chosen = sorted(chosen, key=lambda x: (not standard.search(x[0]), -x[1]))
    kept: list[tuple[str, int]] = []
    for f, sz in chosen:
        if not drop_equal or NOISE.search(f) or not kept or sz < 0.95 * kept[0][1]:
            kept.append((f, sz))
    return kept


def lic_tag(m: dict) -> str | None:
    for t in m.get("tags", []):
        if t.startswith("license:"):
            return t.split(":", 1)[1].lower()
    return None


def text_config(cfg: dict) -> dict:
    for k in ("text_config", "llm_config", "language_config", "thinker_config"):
        if isinstance(cfg.get(k), dict):
            inner = cfg[k]
            if isinstance(inner.get("text_config"), dict):
                inner = inner["text_config"]
            return {**cfg, **inner}
    return cfg


def kv_inputs(cfg: dict | None) -> dict:
    if not cfg:
        return {}
    c = text_config(cfg)
    layers = c.get("num_hidden_layers") or c.get("n_layer") or c.get("num_layers")
    heads = c.get("num_attention_heads") or c.get("n_head")
    kv = c.get("num_key_value_heads") or c.get("multi_query_group_num") or heads
    hidden = c.get("hidden_size") or c.get("n_embd") or c.get("d_model")
    head_dim = c.get("head_dim") or (hidden // heads if hidden and heads else None)
    # MLA (DeepSeek-style) caches a compressed latent instead of per-head K/V.
    mla = c.get("kv_lora_rank")
    ctx = (c.get("max_position_embeddings") or c.get("n_positions") or c.get("seq_length")
           or c.get("max_sequence_length"))
    experts = c.get("num_local_experts") or c.get("n_routed_experts") or c.get("num_experts")
    return {k: v for k, v in {
        "n_layers": layers, "n_heads": heads, "n_kv_heads": kv, "head_dim": head_dim,
        "kv_lora_rank": mla, "qk_rope_head_dim": c.get("qk_rope_head_dim") if mla else None,
        "sliding_window": c.get("sliding_window"), "context_length": ctx,
        "n_experts": experts, "n_experts_per_tok": c.get("num_experts_per_tok"),
        "model_type": c.get("model_type") or cfg.get("model_type"),
    }.items() if v is not None}


def parse_gguf_files(tree: list[dict], model_id: str | None = None) -> dict[str, dict]:
    """quant label -> {file, bytes, shards}; shards summed; label from file or folder name.

    One repo can hold several files with the same label: a draft head or decoder beside the model
    (unsloth/gemma-4-E2B-it-qat-GGUF: MTP/mtp-...-Q8_0.gguf), or several model sizes
    (gguf-org/fastvlm-gguf). Helper files are skipped; of the rest, a file named after the model
    wins, then the largest. (Before 2026-12-22 the first file in the listing won.)"""
    groups: dict[tuple[str, str], dict] = {}
    for f in tree:
        if f.get("type") != "file" or not f["path"].lower().endswith(".gguf"):
            continue
        path = f["path"]
        if "mmproj" in path.lower() or "imatrix" in path.lower() or helper_file(path, model_id or ""):
            continue
        m = None
        for cand in GGUF_RE.finditer(path.upper()):
            m = cand  # last match wins (folder/name prefixes may contain other tokens)
        if not m:
            continue
        label = m.group(1).upper()
        size = (f.get("lfs") or {}).get("size") or f.get("size") or 0
        shard = SHARD_RE.search(path)
        stem = path[: shard.start()] if shard else path
        e = groups.setdefault((label, stem), {"file": path, "bytes": 0, "shards": 0})
        e["bytes"] += size
        e["shards"] += 1
        if shard and int(shard.group(1)) == 1:
            e["file"] = path
    out: dict[str, dict] = {}
    rank = {}
    for (label, stem), e in groups.items():
        r = (bool(model_id) and same_model(model_id, stem + ".gguf"), e["bytes"])
        if label not in out or r > rank[label]:
            out[label], rank[label] = e, r
    return out


def repo_quant_label(repo_id: str, method: str) -> tuple[str | None, float | None]:
    n = repo_id.lower()
    for bits in (2, 3, 4, 5, 6, 8):
        if re.search(rf"(?<!\d){bits}[-_]?bit", n) or re.search(rf"w{bits}a16", n):
            return f"{bits}bit", float(bits)
    if method in ("awq", "gptq"):
        return "4bit", 4.0  # both are 4-bit by default; PREDICTED label, noted in variant
    return None, None


def previous_atlas() -> dict:
    """Model ids and GGUF repos of the published atlas (site/data/atlas.json in the checkout)."""
    path = ROOT / "site" / "data" / "atlas.json"
    out = {"models": set(), "gguf_repo": {}}
    if not present(path):
        return out
    for r in json.loads(path.read_text()).get("records", []):
        out["models"].add(r["model_id"])
        if r.get("quant_method") == "gguf" and r.get("variant_repo_id"):
            out["gguf_repo"].setdefault(r["model_id"], r["variant_repo_id"])
    return out


def benchmark_extras(cfg: dict) -> list[str]:
    """HF ids that leaderboards keyed by repo id (or linking the repo) evaluated, so scored
    models are not lost to download thresholds. Per-source caps live in sources.yaml."""
    bdf = pd.read_parquet(RAW / "benchmarks.parquet")
    out: list[str] = []
    for src, cap in cfg.items():
        g = bdf[bdf["source"] == src]
        if src == "open_llm_leaderboard_v2":
            g = g[g["extra"].fillna("{}").map(lambda e: json.loads(e).get("official", False))]
        if src == "timm_imagenet":
            g = g.sort_values("value", ascending=False)
        ids = []
        for h in g["match_hint"].dropna().astype(str):
            m = re.search(r"huggingface\.co/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)", h)
            h = m.group(1) if m else h
            if re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+", h):
                ids.append(h)
        out.extend(list(dict.fromkeys(ids))[:cap])
    log(f"ingest_hf: {len(set(out))} extra ids from leaderboards")
    return list(dict.fromkeys(out))


def detail_row(http: Http, mid: str, tags_from: list[str]) -> dict | None:
    """One Hub detail call (+ config.json for text / VLM) -> one raw/models.parquet row."""
    d = http.get_json(f"{HF}/api/models/{mid}", params={"blobs": "true"})
    if not d:
        log(f"ingest_hf: no detail for {mid}")
        return None
    card = d.get("cardData") or {}
    st = d.get("safetensors") or {}
    params_by_dtype = st.get("parameters") or {}
    params_total = st.get("total")
    dtype_bytes = sum(DTYPE_BYTES.get(k, 2) * v for k, v in params_by_dtype.items()) or None
    siblings = d.get("siblings") or []
    pipeline_tag = d.get("pipeline_tag") or card.get("pipeline_tag")
    inferred_tag, cfgj = None, None
    has_cfg = any(s["rfilename"] == "config.json" for s in siblings)
    if not pipeline_tag and has_cfg:
        cfgj = http.get_json(f"{HF}/{mid}/resolve/main/config.json")
        inferred_tag = infer_pipeline_tag(d.get("tags", []), cfgj)
        pipeline_tag = inferred_tag
    kvi = {}
    # KV-cache inputs for every LLM-backed tag (audio/video LLMs too: without them Qwen2-Audio
    # got no memory estimate and was demoted to a reference ceiling, recall sweep 2026-12-09)
    if pipeline_tag in KV_FETCH_TAGS and has_cfg:
        cfgj = cfgj or http.get_json(f"{HF}/{mid}/resolve/main/config.json")
        if not cfgj and d.get("gated"):
            # gated repo whose license the token has not accepted (google/gemma-3-4b-it stayed a
            # reference ceiling for lack of a memory estimate): read the same config from unsloth's
            # ungated mirror, which keeps the original config.json
            cfgj = http.get_json(f"{HF}/unsloth/{mid.split('/')[-1]}/resolve/main/config.json")
        kvi = kv_inputs(cfgj)
    lic = card.get("license")
    if isinstance(lic, list):
        lic = lic[0] if lic else None
    return {
        "model_id": d["id"],
        "author": d.get("author") or d["id"].split("/")[0],
        "pipeline_tag": pipeline_tag,
        "listed_under": json.dumps(sorted(set(tags_from) | ({"pipeline_tag_inferred"} if inferred_tag else set()))),
        "library_name": d.get("library_name"),
        "tags": json.dumps(d.get("tags", [])),
        "license": (lic or "").lower() or None,
        "license_name": card.get("license_name"),
        "license_link": card.get("license_link"),
        "gated": str(d.get("gated")) if d.get("gated") else "false",
        "downloads": d.get("downloads"),
        "likes": d.get("likes"),
        "created_at": (d.get("createdAt") or "")[:10] or None,
        "last_modified": (d.get("lastModified") or "")[:10] or None,
        "params_total": params_total,
        "params_by_dtype": json.dumps(params_by_dtype),
        "weights_bytes_files": weight_bytes(siblings, dtype_bytes),
        # per Diffusers component (text_encoder, transformer, vae, ...): video memory is staged
        "weights_bytes_components": json.dumps(weight_bytes_by_component(siblings, dtype_bytes))
        if any(s["rfilename"] == "model_index.json" for s in siblings) else None,
        "weights_bytes_dtype": dtype_bytes,
        "base_model_card": json.dumps(card.get("base_model")) if card.get("base_model") else None,
        "base_models": json.dumps(base_models(d)),
        "conversational": "conversational" in d.get("tags", []),
        "model_index": json.dumps(card.get("model-index")) if card.get("model-index") else None,
        "kv": json.dumps(kvi),
        "has_license_file": any(s["rfilename"].upper().startswith(("LICENSE", "LICENCE"))
                                for s in siblings),
        "license_files": json.dumps([s["rfilename"] for s in siblings
                                     if re.match(r"^(LICEN[CS]E|USE_POLICY|NOTICE)", s["rfilename"], re.I)]),
        "sha": d.get("sha"),
        "weight_files": json.dumps(weight_files(d)),   # name, size, SHA-256 prefix: finds exact re-uploads
        "accessed": today(),
    }


def moved_reason(mid: str, row: dict | None) -> str | None:
    """Why the Hub's answer for `mid` puts no row under that id (None: it does)."""
    if row is None:
        return "deleted or made private on the Hub, or it needs terms we have not accepted"
    if row["model_id"] != mid:
        return f"renamed on the Hub to {row['model_id']}"
    return None


def pinned_info(http: Http, repo_id: str) -> dict:
    """Listing-shaped entry (id, tags, downloads) for a pinned variant repo the listing did not return."""
    d = http.get_json(f"{HF}/api/models/{repo_id}") or {}
    return {"id": repo_id, "tags": d.get("tags") or [], "downloads": d.get("downloads")}


def fetch_variants(http: Http, mdf: pd.DataFrame, vcfg: dict, max_models: int | None = None,
                   allow=(), prev_gguf: dict | None = None) -> list[dict]:
    """Quantized children (GGUF ladder, MLX / AWQ / GPTQ per bit width) of the most downloaded
    text / VLM originals inside the edge bound -> raw/variants.parquet rows."""
    if mdf.empty:
        return []
    # edge scope: only models inside the edge bound get variants (reference ceilings do not)
    edge_max = float(edge_cfg()["max_params"])
    wb = mdf["weights_bytes_files"].fillna(mdf["weights_bytes_dtype"])
    est = pd.Series([settle_params(m, hub_params(float(p) if pd.notna(p) else None, json.loads(t or "{}")),
                                   float(w) if pd.notna(w) else None, isinstance(c, str))[0]
                     for m, p, t, w, c in zip(mdf["model_id"], mdf["params_total"], mdf["params_by_dtype"], wb,
                                              mdf["weights_bytes_components"])], index=mdf.index, dtype=float)
    # curated params_total overrides (classify applies them too) decide the edge bound here as well
    ovr = {o["model_id"]: o["set"]["params_total"]
           for o in (load_yaml(CURATED / "model_overrides.yaml") or {}).get("overrides") or []
           if "params_total" in (o.get("set") or {})}
    est = est.where(~mdf["model_id"].isin(ovr), mdf["model_id"].map(ovr))
    prev_gguf = prev_gguf or {}
    # allowlisted models and models with a published GGUF first (leaderboard-scored 7-9B models with
    # few downloads need a fitting GGUF to stay edge; recall sweep 2026-12-09), then by downloads
    targets = mdf[mdf.pipeline_tag.isin(vcfg["pipeline_tags"]) & (est <= edge_max)] \
        .assign(_allow=lambda x: x["model_id"].isin(set(allow)) | x["model_id"].isin(set(prev_gguf))) \
        .sort_values(["_allow", "downloads"], ascending=[False, False])
    prefer = [a.lower() for a in vcfg.get("gguf_preferred_authors", [])]
    n_targets = max_models or vcfg["max_models"]
    variants = []
    keep_labels = set(vcfg["gguf_types"])
    for _, row in targets.head(n_targets).iterrows():
        mid = row.model_id
        kids = http.get_json(f"{HF}/api/models", params={
            "filter": f"base_model:quantized:{mid}", "sort": "downloads", "direction": "-1",
            "limit": 50}) or []
        # the declared relation is often wrong (a quantized fine-tune or chat model filed under its
        # base): keep only repos named after this model (variant_match, record audit 2026-12-22)
        own = [k for k in kids if same_model(mid, k["id"])]
        if not any(is_quantized_repo(k) == "gguf" for k in own):
            # popular bases have more mislabeled children than one page holds: ask by name too
            seen_ids = {k["id"] for k in own}
            found = http.get_json(f"{HF}/api/models", params={
                "search": f"{mid.split('/')[-1]}-GGUF", "sort": "downloads", "direction": "-1", "limit": 30}) or []
            own += [k for k in found if k["id"] not in seen_ids and same_model(mid, k["id"])
                    and (k["id"].split("/")[0].lower() in {*prefer, mid.split("/")[0].lower()}
                         or mid in {b for ids in base_models(k).values() for b in ids})]
        best: dict[str, list[dict]] = defaultdict(list)
        for k in own:
            meth = is_quantized_repo(k) or "other"
            best[meth].append(k)
        # GGUF: one repo per model, all kept quant labels. Publishers with full quant ladders
        # (same ones the speed/retention harnesses use) first, then the most downloaded.
        gg = best.get("gguf", [])
        gg = sorted(gg, key=lambda k: (prefer.index(k["id"].split("/")[0].lower())
                                       if k["id"].split("/")[0].lower() in prefer else len(prefer),
                                       -(k.get("downloads") or 0)))
        # explicit pin, else the GGUF repo the published atlas used (its MEASURED rows join on it)
        prev_repo = prev_gguf.get(mid)
        pinned = (vcfg.get("gguf_repo_overrides") or {}).get(mid) or (
            prev_repo if prev_repo and same_model(mid, prev_repo) else None)
        if mid in (vcfg.get("gguf_exclude") or {}):   # GGUF exists but loses the model's main ability
            gg = []
        elif pinned:   # same repo as the speed / retention harnesses, so their rows join 1:1
            # a pinned repo outside the top-50 listing still needs its own tags: without them
            # variant_license is None and classify.py skips the repackage license check, so the
            # file silently inherits the original's tier (2026-12-11 build: 16 files from 5 repos)
            gg = ([k for k in gg if k["id"] == pinned] or [pinned_info(http, pinned)]) \
                + [k for k in gg if k["id"] != pinned]
        # last resort: GGUF files the author put next to the original weights
        held = row.get("weight_files")
        if mid not in (vcfg.get("gguf_exclude") or {}) and isinstance(held, str) and ".gguf" in held.lower():
            gg = [k for k in gg if k["id"] != mid][:4] + [{"id": mid, "downloads": row.downloads,
                                                           "tags": json.loads(row.tags or "[]")}]
        for k in gg[:5]:   # the first repo that has a usable file; a pinned one can hold helper files only
            before = len(variants)
            tree = http.get_json(f"{HF}/api/models/{k['id']}/tree/main", params={"recursive": "true"}) or []
            for label, info in parse_gguf_files(tree, mid).items():
                if label not in keep_labels:
                    continue
                variants.append({"model_id": mid, "variant_repo_id": k["id"], "quant_method": "gguf",
                                 "variant_license": lic_tag(k),
                                 "quant_type": label, "quant_bits": GGUF_BITS.get(label),
                                 "format": "gguf", "variant_file": info["file"],
                                 "bytes": info["bytes"], "downloads": k.get("downloads"),
                                 "accessed": today()})
            if len(variants) > before:
                break
        # MLX / AWQ / GPTQ / EXL2: the top repo per bit width
        for meth in ("mlx", "awq", "gptq"):
            seen_bits = set()
            for k in best.get(meth, [])[: vcfg["max_repos_per_method"]]:
                label, bits = repo_quant_label(k["id"], meth)
                if not label or label in seen_bits or label not in vcfg["repo_bit_labels"]:
                    continue
                seen_bits.add(label)
                d = http.get_json(f"{HF}/api/models/{k['id']}", params={"blobs": "true"}) or {}
                variants.append({"model_id": mid, "variant_repo_id": k["id"], "quant_method": meth,
                                 "variant_license": lic_tag(k),
                                 "quant_type": label, "quant_bits": bits,
                                 "format": "mlx" if meth == "mlx" else "safetensors",
                                 "variant_file": None,
                                 "bytes": weight_bytes(d.get("siblings") or []),
                                 "downloads": k.get("downloads"), "accessed": today()})
    return variants


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="use cache only")
    ap.add_argument("--max-variants-models", type=int, default=None)
    ap.add_argument("--extras-from-benchmarks", action="store_true",
                    help="also add models that id-keyed leaderboards evaluated (raw/benchmarks.parquet)")
    args = ap.parse_args()

    cfg = load_config("sources.yaml")["hf_inventory"]
    token = get_key("HF_TOKEN")
    http = Http(token=token, min_interval_s=cfg.get("min_interval_s", 0.35), offline=args.offline)
    allow = set(cfg.get("allowlist", []))
    deny = set(cfg.get("denylist", []))

    v1 = sub_areas(scope={"v1"})
    tag_to_subareas: dict[str, list[str]] = defaultdict(list)
    for sid, sa in v1.items():
        for t in sa.get("hf_pipeline_tags", []):
            tag_to_subareas[t].append(sid)

    ex_authors = {a.lower() for a in cfg.get("exclude_authors", [])}
    ex_pats = [re.compile(p, re.I) for p in cfg.get("exclude_name_patterns", [])]

    def excluded(mid: str) -> bool:
        return (mid in deny or mid.split("/")[0].lower() in ex_authors
                or any(p.search(mid.split("/")[-1]) for p in ex_pats)
                or (mid not in allow and refused(mid, mid in in_catalog)))

    prev = previous_atlas()
    in_catalog = prev["models"]

    # ---- 1. candidate listing: top-by-downloads per tag, then the extra listings
    picked: dict[str, dict] = {}
    listings = []
    for tag in sorted(tag_to_subareas):
        tc = {**cfg["defaults"], **cfg.get("per_tag", {}).get(tag, {})}
        if not tc.get("skip"):
            listings.append((tag, tag, {"pipeline_tag": tag, "sort": "downloads"}, tc))
    for ex in cfg.get("extra_listings", []):
        tc = {**cfg["defaults"], **{k: v for k, v in ex.items() if k not in ("name", "params")}}
        listings.append((ex["name"], ex["pipeline_tag"],
                         {"pipeline_tag": ex["pipeline_tag"], **ex["params"]}, tc))
    bases_of_quants: list[str] = []
    filtered_log: list[dict] = []
    for label, tag, params, tc in listings:
        rows = hf_list(http, {**params, "direction": "-1"}, tc["max_list"])
        kept = 0
        for m in rows:
            mid = m["id"]
            if excluded(mid) or m.get("private") or m.get("disabled"):
                if refused(mid, mid in in_catalog) and (m.get("downloads") or 0) >= 10000:
                    filtered_log.append({"listing": label, "model_id": mid, "downloads": m.get("downloads"),
                                         "likes": m.get("likes"), "reason": f"helper_{helper_kind(mid)}"})
                continue
            if label.startswith("trending") and is_quantized_repo(m):
                # a trending quant (e.g. a new ternary GGUF) points at an original worth listing
                bases_of_quants.extend(base_models(m).get("quantized", []))
            listed = mid in allow
            if not listed:
                if tc.get("allowlist_only"):
                    continue
                if (m.get("downloads") or 0) < tc["min_downloads"] or (m.get("likes") or 0) < tc["min_likes"]:
                    continue
            why = ("quantized" if is_quantized_repo(m) else "adapter" if is_adapter(m)
                   else "reupload" if is_reupload(m) else None)
            if why:
                if len(filtered_log) < 4000 and (m.get("downloads") or 0) >= 10000:
                    filtered_log.append({"listing": label, "model_id": mid, "downloads": m.get("downloads"),
                                         "likes": m.get("likes"), "reason": why})
                continue
            if kept >= tc["max_keep"] and not listed:
                continue
            picked.setdefault(mid, {"listing": m, "tags_from": []})["tags_from"].append(label)
            kept += 1
        log(f"ingest_hf: {label}: listed {len(rows)}, kept {kept}")
    for mid in allow - set(picked):
        picked[mid] = {"listing": {"id": mid}, "tags_from": ["allowlist"]}
    # sticky catalog: a model the published atlas already lists stays in, even when its downloads
    # dip under a listing bar or the Hub listing order shifts (a rebuild on 2026-12-09 otherwise dropped
    # 133 cataloged models, some with MEASURED rows). It leaves only if the Hub detail call fails
    # (deleted, renamed, private) or a filter rule now rejects it.
    for mid in sorted(prev["models"] - set(picked)):
        if not excluded(mid):
            picked[mid] = {"listing": {"id": mid}, "tags_from": ["previous_atlas"]}
    if args.extras_from_benchmarks and (RAW / "benchmarks.parquet").exists():
        for mid in benchmark_extras(cfg.get("benchmark_extras", {})):
            if mid not in picked and not excluded(mid):
                picked[mid] = {"listing": {"id": mid}, "tags_from": ["evaluated_by_leaderboard"]}
    # models the atlas's own evaluation workflows measured (data/measured/quality/*.csv), so
    # every MEASURED row has a record to attach to even below the listing thresholds
    qdir = ROOT / "data" / "measured" / "quality"
    for f in sorted(qdir.glob("*.csv")) if qdir.exists() else []:
        try:
            ids = pd.read_csv(f, usecols=["source_model"])["source_model"].dropna().unique()
        except (ValueError, pd.errors.EmptyDataError):
            continue
        for mid in ids:
            if "/" in str(mid) and mid not in picked and not excluded(mid):
                picked[mid] = {"listing": {"id": mid}, "tags_from": ["measured_by_atlas"]}
    for mid in dict.fromkeys(bases_of_quants):
        if mid not in picked and not excluded(mid):
            picked[mid] = {"listing": {"id": mid}, "tags_from": ["base_of_trending_quant"]}

    # ---- 2. details
    models = []
    moved: dict[str, str] = {}   # id we asked for -> why it is not in this ingest under that id
    renamed: set[str] = set()     # new ids of cataloged models
    for i, (mid, p) in enumerate(sorted(picked.items())):
        row = detail_row(http, mid, p["tags_from"])
        if row:
            models.append(row)
            if mid in prev["models"] and row["model_id"] != mid:
                renamed.add(row["model_id"])
        why = moved_reason(mid, row)
        if why:
            moved[mid] = why
        if i % 50 == 0:
            log(f"ingest_hf: details {i}/{len(picked)} (calls {http.calls}, cache {http.cache_hits})")

    # exact copies: a repo that is new to the atlas and whose weight files are, byte for byte, those of an
    # older cataloged model is left out. Models the atlas already lists are never removed here, also not
    # when they were renamed: the new id then has the same files as the old one.
    weights = KnownWeights(ROOT / "data" / "lineage" / "hub.jsonl", prev["models"])
    unique = []
    for row in models:
        mid = row["model_id"]
        twin = None if mid in prev["models"] or mid in allow or mid in renamed \
            or re.search("measured_by_atlas|evaluated_by_leaderboard", row["listed_under"]) else weights.twin(mid, row["created_at"], json.loads(row["weight_files"]))
        if twin:
            log(f"ingest_hf: {mid} left out: same weight files as {twin}")
            filtered_log.append({"listing": "details", "model_id": mid, "downloads": row["downloads"],
                                 "likes": row["likes"], "reason": f"same weights as {twin}"})
        else:
            unique.append(row)
    # the Hub answers a renamed repository under its new id, which the catalog may already hold
    mdf = pd.DataFrame(unique).drop_duplicates("model_id", ignore_index=True)

    # ---- 3. quantized variants for top text / VLM originals
    vdf = pd.DataFrame(fetch_variants(http, mdf, cfg["variants"], args.max_variants_models,
                                       allow=allow, prev_gguf=prev["gguf_repo"]))

    RAW.mkdir(parents=True, exist_ok=True)
    moved |= {m: "on the list of helper repositories (curated/helper_repos.yaml)" for m in sorted(in_catalog)
              if m not in moved and m not in allow and refused(m, True)}
    write_json(RAW / "moved_models.json", moved)   # tools/weekly_losses.py names the reason
    mdf.to_parquet(RAW / "models.parquet", index=False)
    vdf.to_parquet(RAW / "variants.parquet", index=False)

    inv_cols = ["model_id", "pipeline_tag", "license", "downloads", "likes", "created_at",
                "params_total", "gated", "accessed"]
    KNOWLEDGE.mkdir(parents=True, exist_ok=True)
    mdf.sort_values("downloads", ascending=False)[inv_cols].to_csv(
        KNOWLEDGE / "20_model_inventory.csv", index=False, quoting=csv.QUOTE_MINIMAL)
    rep = KNOWLEDGE.parent / "reports"
    rep.mkdir(parents=True, exist_ok=True)
    (pd.DataFrame(filtered_log, columns=["listing", "model_id", "downloads", "likes", "reason"])
     .drop_duplicates("model_id").sort_values("downloads", ascending=False).head(300)
     .to_csv(rep / "ingest_filtered_top.csv", index=False))
    log(f"ingest_hf: {len(mdf)} models, {len(vdf)} variants; http calls {http.calls}, "
        f"cache hits {http.cache_hits}; token={'yes' if token else 'no'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
