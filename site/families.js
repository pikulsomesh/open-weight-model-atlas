// Model families for the family filter (Qwen, Llama, Gemma, Mistral, ...).
// A family is matched from a record's family, base model and repo id, so fine-tunes and
// quantized re-uploads by other accounts (e.g. an abliterated Qwen3) group with their base
// family. First rule that matches wins, so narrower names (Nemotron, TinyLlama, LLaVA) come
// before broader ones (Llama). Anything unmatched falls back to the Hugging Face account name.
(function () {
  "use strict";
  const RULES = [
    ["Nemotron", /nemotron/], ["DeepSeek", /deepseek/], ["TinyLlama", /tinyllama/], ["LLaVA", /llava/],
    ["Qwen", /qwen|qwq/], ["Llama", /llama(?!da)/], ["Gemma", /gemma/],
    ["Mistral", /mistral|ministral|mixtral|voxtral|pixtral|devstral|magistral|codestral/],
    ["Phi", /(^|[\/\s_-])phi[-_]?\d/], ["Granite", /granite/], ["SmolLM / SmolVLM", /smollm|smolvlm/],
    ["LFM (Liquid)", /(^|[\/\s_-])lfm/], ["Falcon", /falcon/], ["OLMo", /olmo/], ["InternVL / InternLM", /intern(vl|lm|-?s1)/],
    ["MiniCPM", /minicpm/], ["Yi", /(^|\/)yi[-_]/], ["GLM", /(^|[\/\s_-])(chat)?glm/], ["Pythia", /pythia/],
    ["gpt-oss", /gpt-oss/], ["GPT-2", /(^|\/)(distil)?gpt2/], ["Kimi", /kimi/], ["MiniMax", /minimax/], ["Hunyuan", /hunyuan/],
    ["EXAONE", /exaone/], ["Ovis", /ovis/], ["Molmo", /molmo/], ["Moondream", /moondream/], ["StableLM", /stablelm/],
    ["BLOOM", /bloom/], ["Whisper", /whisper/], ["Wav2Vec2", /wav2vec/], ["MMS", /(^|[\/\s_-])mms[-_]/],
    ["Parakeet", /parakeet/], ["Canary", /canary/], ["Moonshine", /moonshine/], ["Kokoro", /kokoro/],
    ["FLUX", /flux/], ["Stable Diffusion", /stable-diffusion|stable-cascade|sdxl|(^|[\/\s_-])sd-?[1-3]/],
    ["BGE", /(^|[\/\s_-])bge/], ["GTE", /(^|[\/\s_-])gte/], ["E5", /(^|[\/\s_-])(multilingual-)?e5[-_]/],
    ["Jina", /jina/], ["Nomic", /nomic/], ["mxbai", /mxbai/], ["Snowflake Arctic", /arctic-embed/],
    ["SAM", /(^|[\/\s_-])sam[-_\d]|segment-anything/], ["YOLO", /yolo/], ["DETR / RT-DETR", /detr/],
    ["Florence", /florence/], ["SigLIP / CLIP", /siglip|(^|[\/\s_-])clip/], ["DINO", /dino/],
    ["ConvNeXt", /convnext/], ["ViT", /(^|[\/\s_-])vit[-_]/], ["SegFormer", /segformer/], ["MusicGen", /musicgen/],
  ];
  const cache = new Map();
  // rec: an atlas record (family, base_model, model_id). Returns a display name.
  function familyOf(rec) {
    const id = rec.model_id || "";
    if (cache.has(id)) return cache.get(id);
    const hay = [rec.family, rec.base_model, id].filter(Boolean).join(" ").toLowerCase();
    let name = null;
    for (const [n, re] of RULES) if (re.test(hay)) { name = n; break; }
    name ||= id.split("/")[0] || "Other";
    cache.set(id, name);
    return name;
  }
  const NAMED = new Set(RULES.map((r) => r[0]));
  // true for a named family, false for the account-name fallback.
  const isNamed = (name) => NAMED.has(name);
  window.ATLAS_FAMILY = { familyOf, isNamed, RULES };
})();
