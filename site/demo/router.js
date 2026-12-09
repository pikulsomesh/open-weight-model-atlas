// In-browser router and planner. Contract: docs/hotswap_contract.md.
//
// The router is the only model loaded when the page opens: all-MiniLM-L6-v2 (23 MB).
// Decisions, in order:
//  1. Attachments and session artifacts decide what input a step has (audio, image, text).
//  2. Transparent keyword rules catch clear requests ("read it aloud", "draw", "summarize").
//  3. When no rule fires, the nearest labelled example by MiniLM cosine similarity decides
//     among the text routes. This replaces the old "default to chat".
// One prompt can hold several steps ("describe this photo, then read it aloud"): the
// planner splits it, routes each step, and inserts bridge steps when a step needs text but
// only has an image or audio (describe first, or transcribe first).

export const RULES = [
  { route: "make-video", why: "asks for a video", re: /\b(video|animat(e|ion)|movie|clip)\b/i, needs: /\b(make|create|generate|turn|render|produce|animate|into|out of|want|need|give me)\b/i },
  { route: "speak", why: "asks for spoken audio", re: /\b(read (it|this|that|them)?\s*(aloud|out loud)|out loud|aloud|say (it|this|that)|speak (it|this|that)?|text[- ]to[- ]speech|voice[- ]?over|narrat\w*|(make|create|generate|produce|turn \w+ into)( an?)? (audio|speech|voice)|audio (version|of it|from it|out of it))\b/i },
  { route: "transcribe", why: "asks for a transcript", re: /\b(transcri(be|pt|ption)|what (did|does) (he|she|they|it) say|subtitles?)\b/i, input: "audio" },
  { route: "make-image", why: "asks for a new picture", re: /\b(draw|paint|sketch|illustrate|(make|create|generate|design|render|produce|show me)\b[^.?!\n]{0,40}\b(image|picture|photo|logo|illustration|drawing|poster|icon|artwork|painting))\b/i, unless: /\b(prompt|describe|caption|what is in)\b/i },
  { route: "classify-image", why: "asks to label an image", re: /\b(classify|label|what (kind|type|breed|species) of|which (animal|object))\b/i, input: "image" },
  { route: "describe-image", why: "asks about an image", re: /\b(describe|caption|what('?s| is) (in|on|shown)|what do you see|read the (text|sign|label)|ocr|how many|this (image|photo|picture|screenshot))\b/i, input: "image" },
  { route: "summarize", why: "asks for a summary", re: /\b(summari[sz]e|summary|tl;?dr|key points|condense)\b/i },
  { route: "similarity", why: "asks to compare sentences", re: /\b(compare|similar(ity)?|same meaning|paraphrase|closest)\b/i, needsLines: 2 },
  { route: "code", why: "mentions code", re: /```|\b(code|function|python|javascript|typescript|java|rust|c\+\+|sql|regex|bash|script|bug|compile|class|api|json|html|css)\b/i },
  { route: "reasoning", why: "asks for reasoning or maths", re: /\b(why|prove|step[- ]by[- ]step|reason|calculate|solve|how many|probability|equation|math|riddle|puzzle)\b|\d+\s*[-+*/^×÷]\s*\d+/i },
];

// Labelled examples per text route for the embedding router.
export const EXAMPLES = {
  chat: ["Write a short friendly email inviting my team to lunch on Friday.", "Give me three name ideas for a bakery.", "What is a good way to start learning the guitar?", "Help me design a poster for a jazz night and write the image prompt for it."],
  reasoning: ["If a train leaves at 3pm going 60 km/h, how far has it gone by 5:30pm?", "Why is the sky blue? Explain step by step.", "A bat and a ball cost $1.10 together. The bat costs $1 more than the ball. How much is the ball?"],
  code: ["Write a Python function that checks whether a string is a palindrome.", "Explain what this regex does: ^\\d{3}-\\d{4}$", "Fix the bug: for (i = 0; i <= arr.length; i++) sum += arr[i]"],
  summarize: ["Summarize this article in three sentences: ...", "TL;DR of the following meeting notes: ...", "Give me the key points of this report."],
};

// Example prompts shown as chips: single routes and multi-model chains.
export const SCENARIOS = [
  { label: "Chat", prompt: "Give me three name ideas for a bakery." },
  { label: "Code", prompt: "Write a Python function that checks whether a string is a palindrome." },
  { label: "Maths", prompt: "A bat and a ball cost $1.10 together. The bat costs $1 more than the ball. How much is the ball?" },
  { label: "Compare sentences", prompt: "Compare these sentences:\nThe cat sat on the mat.\nA cat was sitting on a rug.\nStock prices fell sharply today." },
  { label: "Chain: idea → image prompt → picture", prompt: "Help me design a logo for a bakery called Biscuit and write a short image prompt for it, then draw it.", chain: true },
  { label: "Chain: photo → description → speech", prompt: "Describe this photo, then read the description aloud.", chain: true, needs: "image" },
  { label: "Chain: answer → summary → speech", prompt: "Explain how a heat pump works, then summarize that in two sentences, then read it aloud.", chain: true },
];

// Which input each route consumes. text = the step's own text or the previous output.
export const ROUTE_INPUT = {
  chat: "text", reasoning: "text", code: "text", summarize: "text", similarity: "text",
  speak: "text", "make-image": "text", "make-video": "image-or-text",
  transcribe: "audio", "describe-image": "image", "classify-image": "image",
};
export const ROUTE_OUTPUT = {
  chat: "text", reasoning: "text", code: "text", summarize: "text", similarity: "table",
  speak: "audio", "make-image": "image", "make-video": "video",
  transcribe: "text", "describe-image": "text", "classify-image": "labels",
};
const TEXT_ROUTES = Object.keys(EXAMPLES);

// Split one prompt into steps on explicit sequencing words.
// "then" splits only after a comma, "and" or a full stop, so "if x then y" stays one step.
const SPLIT = /\s*(?:,\s*(?:and\s+)?then\b|\band then\b|[.;]\s*then\b|,?\s*\bafter that\b,?|,?\s*\bafterwards\b,?|[.;]\s*(?:finally|next|now|also)\b,?)\s*/i;
export function splitSteps(text) {
  // Never split inside code blocks or multi-line pasted material.
  if (/```/.test(text) || text.length > 1500) return [text];
  const parts = text.split(SPLIT).map((s) => s.trim().replace(/^[,.;:]\s*/, "")).filter((s) => s.length > 2);
  return parts.length ? parts : [text];
}

export function ruleRoute(text, ctx = {}) {
  const lines = text.split("\n").map((s) => s.trim()).filter(Boolean);
  for (const r of RULES) {
    if (!r.re.test(text)) continue;
    if (r.needs && !r.needs.test(text) && text.trim().split(/\s+/).length > 4) continue; // "…, then a video" needs no verb
    if (r.unless && r.unless.test(text)) continue;
    if (r.needsLines && lines.length < r.needsLines + 1) continue;
    if (r.input === "image" && !ctx.hasImage) continue;
    if (r.input === "audio" && !ctx.hasAudio) continue;
    return { route: r.route, why: `rule: ${r.why}`, by: "rules" };
  }
  if (ctx.attached === "audio") return { route: "transcribe", why: "audio attached", by: "input" };
  if (ctx.attached === "image") return { route: "describe-image", why: "image attached", by: "input" };
  if (text.length > 1500) return { route: "summarize", why: "rule: long text (over 1,500 characters)", by: "rules" };
  return null;
}

// examplesEmb: {route: [vectors]}, q: vector. Returns best route by max cosine.
export function embeddingRoute(q, examplesEmb) {
  let best = { route: "chat", score: -1 };
  const scores = {};
  for (const [route, vecs] of Object.entries(examplesEmb)) {
    const s = Math.max(...vecs.map((v) => v.reduce((a, x, i) => a + x * q[i], 0)));
    scores[route] = s;
    if (s > best.score) best = { route, score: s };
  }
  return { route: best.route, why: `router model: closest examples are "${best.route}" (cosine ${best.score.toFixed(2)})`, scores, by: "embedding" };
}

// Build a plan for one user turn.
//   text: the prompt; attached: "image" | "audio" | null
//   session: {latest(kind) -> artifact|null}
//   embed: async (text) -> vector | null   (the resident router; null = rules only)
//   examplesEmb: route -> vectors
// Returns [{id, route, text, why, by, input: {kind, from}, depends_on}]
export async function plan(text, { attached = null, session, embed = null, examplesEmb = null, manualRoute = null } = {}) {
  const has = (k) => attached === k || !!session?.latest(k);
  const segs = manualRoute ? [text] : splitSteps(text || "");
  const steps = [];
  let prevOut = null; // kind the previous step produces
  for (let i = 0; i < segs.length; i++) {
    const seg = segs[i];
    const ctx = { hasImage: has("image") || prevOut === "image", hasAudio: has("audio") || prevOut === "audio", attached: i === 0 ? attached : null };
    let r = manualRoute ? { route: manualRoute, why: "chosen by you", by: "manual" } : ruleRoute(seg, ctx);
    if (!r && i === 0 && attached && !seg) r = { route: attached === "audio" ? "transcribe" : "describe-image", why: `${attached} attached`, by: "input" };
    if (!r && embed && examplesEmb) {
      const q = await embed(seg);
      r = embeddingRoute(q, Object.fromEntries(Object.entries(examplesEmb).filter(([k]) => TEXT_ROUTES.includes(k))));
    }
    if (!r) r = { route: "chat", why: "rule: no specific signal, default to general chat", by: "rules" };
    // Bridge: a text-consuming step whose only input is an image or audio (from this turn).
    const needs = ROUTE_INPUT[r.route];
    const source = i === 0 ? attached : prevOut;
    if (needs === "text" && (source === "image" || source === "audio") && r.route !== "make-image" && !refersToText(seg)) {
      const bridge = source === "image" ? "describe-image" : "transcribe";
      steps.push({ route: bridge, text: source === "image" ? "Describe this image in two or three sentences." : "", why: `bridge: "${r.route}" needs text, so the ${source} is turned into text first`, by: "planner", bridge: true });
      prevOut = "text";
    }
    steps.push({ route: r.route, text: seg, why: r.why, by: r.by, scores: r.scores });
    prevOut = ROUTE_OUTPUT[r.route] === "labels" || ROUTE_OUTPUT[r.route] === "table" ? "text" : ROUTE_OUTPUT[r.route];
  }
  return steps.map((s, i) => ({ ...s, id: `p${i + 1}`, depends_on: i ? [`p${i}`] : [] }));
}

// "make an image of a red fox" carries its own text; "draw it" / "read that aloud" refers back.
export function refersToText(seg) {
  const own = seg.replace(/\b(please|now|okay|ok|then|and|also|can you|could you|go ahead and)\b/gi, "").replace(RULES.find((r) => r.route === "speak").re, "").trim();
  return /:\s*\S/.test(seg) || own.split(/\s+/).filter((w) => w.length > 3 && !/^(it|this|that|them|image|picture|audio|description|answer|result|aloud)$/i.test(w)).length >= 3;
}

// Route transitions people are likely to make next (prior, before this session's own counts).
export const NEXT_PRIOR = {
  chat: { chat: 3, "make-image": 1, speak: 1, summarize: 1 },
  reasoning: { reasoning: 2, chat: 2 },
  code: { code: 3, chat: 1 },
  summarize: { speak: 2, chat: 2 },
  transcribe: { summarize: 2, chat: 2 },
  speak: { chat: 2 },
  "describe-image": { speak: 2, chat: 2, "make-image": 1 },
  "classify-image": { "describe-image": 2, chat: 1 },
  "make-image": { "describe-image": 2, "make-video": 1, "make-image": 1 },
  similarity: { similarity: 2, chat: 1 },
};
// counts: {from: {to: n}} from this session. Returns routes sorted by likelihood.
export function predictNext(lastRoute, counts = {}) {
  const p = { ...(NEXT_PRIOR[lastRoute] || { chat: 1 }) };
  for (const [to, n] of Object.entries(counts[lastRoute] || {})) p[to] = (p[to] || 0) + 2 * n;
  const tot = Object.values(p).reduce((a, b) => a + b, 0);
  return Object.entries(p).sort((a, b) => b[1] - a[1]).map(([route, n]) => ({ route, p: n / tot }));
}

// Choose a model for the route. Order: the user's pick, an already-loaded candidate,
// then the best-ranked candidate that fits the budget.
export function pickModel(route, catalog, { budgetMb, loaded, sizes, hasWebGPU, choice = {} }) {
  const reasons = [];
  let cands = catalog.filter((m) => m.route === route || (m.also_routes || []).includes(route)).sort((a, b) => a.rank - b.rank);
  if (choice[route]) {
    const m = catalog.find((x) => x.id === choice[route]);
    if (m && (!m.requires_webgpu || hasWebGPU)) return { model: m, why: "your choice in Models and settings" };
    if (m) reasons.push(`your choice ${m.label} needs WebGPU, which this browser lacks`);
  }
  if (!hasWebGPU && cands.some((m) => m.requires_webgpu)) {
    cands = cands.filter((m) => !m.requires_webgpu);
    if (!reasons.length) reasons.push("the model for this task needs WebGPU, which this browser lacks");
    if (!cands.length && TEXT_ROUTES.includes(route)) {
      cands = catalog.filter((m) => m.route === "chat" && !m.requires_webgpu).sort((a, b) => a.rank - b.rank);
      reasons.push("using the general chat model instead");
    }
  }
  if (!cands.length) return { model: null, why: [...reasons, `no browser model for "${route}"`].join("; ") };
  const already = cands.find((m) => loaded.has(m.id));
  if (already) return { model: already, why: [...reasons, "already in memory, no load needed"].join("; ") };
  for (const m of cands) {
    const mb = sizes[m.id]?.mb ?? estimateMb(m, hasWebGPU);
    if (mb <= budgetMb) {
      reasons.push(`${m.label} fits the ${budgetMb} MB budget (${Math.round(mb)} MB)`);
      return { model: m, why: reasons.join("; ") };
    }
    reasons.push(`${m.label} needs ~${Math.round(mb)} MB, over budget`);
  }
  const smallest = cands.reduce((a, b) => ((sizes[a.id]?.mb ?? 1e9) < (sizes[b.id]?.mb ?? 1e9) ? a : b));
  reasons.push(`falling back to the smallest option, ${smallest.label}`);
  return { model: smallest, why: reasons.join("; ") };
}

// PREDICTED weights size when the Hub API is unreachable:
// ~0.6 bytes/param for 4-bit (incl. embeddings kept at higher precision), 1.1 for 8-bit.
export function estimateMb(m, hasWebGPU) {
  if (m.size_hint_mb) return m.size_hint_mb;
  const dt = m.dtype[hasWebGPU && m.prefer_device !== "wasm" ? "webgpu" : "wasm"];
  const d = typeof dt === "string" ? dt : "q4";
  const bpp = d.startsWith("q4") ? 0.6 : d === "q8" ? 1.1 : d === "fp16" ? 2 : 4;
  return (m.params_b || 0.5) * 1000 * bpp;
}
