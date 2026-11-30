// In-browser router: picks a route (task) for a request, then a model for it.
//
// Two text routers are offered:
//  - "rules": transparent keyword rules, instant, no download (default).
//  - "embedding": nearest labelled example by all-MiniLM-L6-v2 cosine
//    similarity (23 MB). Reuses the similarity model from the catalog.
// Attachments decide the modality before either router runs.
// The router design and its benchmark live in the router work (router/,
// docs/router_design.md); this file mirrors its decisions for the browser.

export const RULES = [
  { route: "summarize", why: "asks for a summary", re: /\b(summari[sz]e|summary|tl;?dr|key points|condense)\b/i },
  { route: "similarity", why: "asks to compare sentences", re: /\b(compare|similar(ity)?|same meaning|paraphrase|closest)\b/i, needsLines: 2 },
  { route: "code", why: "mentions code", re: /```|\b(code|function|python|javascript|typescript|java|rust|c\+\+|sql|regex|bash|script|bug|compile|class|api|json|html|css)\b/i },
  { route: "reasoning", why: "asks for reasoning or maths", re: /\b(why|prove|step[- ]by[- ]step|reason|calculate|solve|how many|probability|equation|math|riddle|puzzle)\b|\d+\s*[-+*/^×÷]\s*\d+/i },
];

// Labelled examples per route for the embedding router (and UI examples).
export const EXAMPLES = {
  chat: ["Write a short friendly email inviting my team to lunch on Friday.", "Give me three name ideas for a bakery.", "What is a good way to start learning the guitar?"],
  reasoning: ["If a train leaves at 3pm going 60 km/h, how far has it gone by 5:30pm?", "Why is the sky blue? Explain step by step.", "A bat and a ball cost $1.10 together. The bat costs $1 more than the ball. How much is the ball?"],
  code: ["Write a Python function that checks whether a string is a palindrome.", "Explain what this regex does: ^\\d{3}-\\d{4}$", "Fix the bug: for (i = 0; i <= arr.length; i++) sum += arr[i]"],
  summarize: ["Summarize this article in three sentences: ...", "TL;DR of the following meeting notes: ...", "Give me the key points of this report."],
  similarity: ["Compare these sentences:\nThe cat sat on the mat.\nA cat was sitting on a rug.\nStock prices fell sharply today."],
};

export function ruleRoute(text) {
  const lines = text.split("\n").map((s) => s.trim()).filter(Boolean);
  for (const r of RULES) {
    if (!r.re.test(text)) continue;
    if (r.needsLines && lines.length < r.needsLines + 1) continue;
    return { route: r.route, why: `rule: ${r.why}` };
  }
  if (text.length > 1500) return { route: "summarize", why: "rule: long text (over 1,500 characters)" };
  return { route: "chat", why: "rule: no specific signal, default to general chat" };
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
  return { route: best.route, why: `embedding: closest examples are "${best.route}" (cosine ${best.score.toFixed(2)})`, scores };
}

// Choose a model for the route given the memory budget and loaded set.
// Prefers an already-loaded model, then the best-ranked one that fits.
export function pickModel(route, catalog, { budgetMb, loaded, sizes, hasWebGPU }) {
  const reasons = [];
  let cands = catalog.filter((m) => m.route === route).sort((a, b) => a.rank - b.rank);
  if (!hasWebGPU && cands.some((m) => m.requires_webgpu)) {
    cands = cands.filter((m) => !m.requires_webgpu);
    reasons.push("the specialist for this task needs WebGPU, which this browser lacks");
    if (!cands.length) {
      cands = catalog.filter((m) => m.route === "chat" && !m.requires_webgpu).sort((a, b) => a.rank - b.rank);
      reasons.push("using the general chat model instead");
    }
  }
  if (!cands.length) return { model: null, why: `no model for route ${route}` };
  const already = cands.find((m) => loaded.has(m.id));
  if (already) return { model: already, why: [...reasons, "already loaded, no download needed"].join("; ") };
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

// ESTIMATED weights size when the Hub API is unreachable:
// ~0.6 bytes/param for 4-bit (incl. embeddings kept at higher precision), 1.1 for 8-bit.
export function estimateMb(m, hasWebGPU) {
  const dt = m.dtype[hasWebGPU && m.prefer_device !== "wasm" ? "webgpu" : "wasm"];
  const bpp = dt.startsWith("q4") ? 0.6 : dt === "q8" ? 1.1 : dt === "fp16" ? 2 : 4;
  return m.params_b * 1000 * bpp;
}
