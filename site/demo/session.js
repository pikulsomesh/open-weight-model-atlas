// Session memory that lives outside every model (contract: docs/hotswap_contract.md §2-3).
//
// Models come and go; the session stays. Each turn records which route and model produced
// it, and every non-text artifact (image, audio) carries a text surrogate (caption,
// transcript, or the prompt that made it). When a model starts cold, buildPacket() gives
// it a handoff: pinned facts, a rolling summary of older turns, artifact cards, the last
// k turns verbatim, then the current instruction, trimmed to that model's context budget.
// Everything stays in this tab; nothing is uploaded.

const tok = (s) => Math.ceil(String(s || "").length / 4); // PREDICTED: ~4 characters per token
const clip = (s, n) => { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1) + "…" : s; };

export const SYSTEM = {
  chat: "You are a helpful, concise assistant running locally on the user's device.",
  reasoning: "You solve problems step by step and give the final answer clearly.",
  code: "You are a concise coding assistant.",
};

export class Session {
  constructor() { this.reset(); }

  reset() {
    this.id = "s_" + new Date().toISOString().slice(0, 10).replace(/-/g, "") + "_" + Math.random().toString(36).slice(2, 6);
    this.turns = [];
    this.pinned = [];
    this.blobs = new Map(); // artifact id -> Blob (never serialized)
    this.transitions = {};  // from route -> {to route: n}
    this.lastRoute = null;
    this.n = 0;
  }

  nextId(prefix) { return `${prefix}${++this.n}`; }

  addUser(text, attachments = [], plan = []) {
    const artifacts = attachments.map((a) => this.addArtifact(a.kind, a.blob, { surrogate_text: "", produced_by: null, spec: a.name || null }));
    const t = { id: this.nextId("t"), role: "user", text, artifacts, plan };
    this.turns.push(t);
    for (const f of extractFacts(text)) this.pin(f, "auto");
    return t;
  }

  addAssistant({ step, route, model, text = "", artifacts = [], packet = null }) {
    const t = { id: this.nextId("t"), role: "assistant", step, route, model, text, artifacts, packet_tokens: packet?.total ?? null };
    this.turns.push(t);
    if (this.lastRoute) {
      const m = (this.transitions[this.lastRoute] ||= {});
      m[route] = (m[route] || 0) + 1;
    }
    this.lastRoute = route;
    return t;
  }

  addArtifact(kind, blob, meta = {}) {
    const id = this.nextId("a");
    if (blob) this.blobs.set(id, blob);
    return { id, kind, ref: blob ? "blob" : null, surrogate_text: meta.surrogate_text || "", produced_by: meta.produced_by || null, spec: meta.spec || null };
  }

  // Give an image or audio a text stand-in once some model has described it.
  setSurrogate(artifactId, text) {
    for (const t of this.turns) for (const a of t.artifacts) if (a.id === artifactId) a.surrogate_text = text;
  }

  artifacts() { return this.turns.flatMap((t) => t.artifacts.map((a) => ({ ...a, turn: t.id }))); }
  latest(kind) { const all = this.artifacts().filter((a) => a.kind === kind); return all.at(-1) || null; }
  lastAssistantText() { for (let i = this.turns.length - 1; i >= 0; i--) if (this.turns[i].role === "assistant" && this.turns[i].text) return this.turns[i].text; return ""; }

  pin(fact, by = "user") { fact = clip(fact, 120); if (fact && !this.pinned.some((p) => p.text.toLowerCase() === fact.toLowerCase())) this.pinned.push({ text: fact, by }); }
  unpin(i) { this.pinned.splice(i, 1); }

  // Extractive rolling summary of everything older than the last k turns. No model call:
  // summarizing with a model would mean loading one just to swap another in.
  summary(k) {
    const old = this.turns.slice(0, Math.max(0, this.turns.length - k));
    return old.map((t) => t.role === "user"
      ? `User: ${clip(t.text, 140)}${t.artifacts.length ? ` [attached ${t.artifacts.map((a) => a.kind).join(", ")}]` : ""}`
      : `Assistant (${t.route}): ${clip(t.text || t.artifacts.map((a) => a.surrogate_text).join(" "), 160)}`).join("\n");
  }

  // The handoff packet for a text model. Returns {messages, parts, total, budget}.
  buildPacket({ route, instruction, ctxTokens = 4096, reserveOut = 512, k = 4 }) {
    const budget = Math.max(256, ctxTokens - reserveOut);
    const parts = [];
    const add = (name, text) => { if (text) parts.push({ name, text, tokens: tok(text) }); };
    add("system", SYSTEM[route] || SYSTEM.chat);
    add("pinned facts", this.pinned.length ? "Keep in mind: " + this.pinned.map((p) => p.text).join("; ") + "." : "");
    add("summary", this.summary(k) ? "Earlier in this conversation:\n" + this.summary(k) : "");
    const cards = this.artifacts().filter((a) => a.surrogate_text).slice(-4)
      .map((a) => `[${a.kind} ${a.id}${a.produced_by ? ` made by ${a.produced_by.model.split("/").pop()}` : ""}] ${clip(a.surrogate_text, 300)}`);
    add("artifact cards", cards.length ? "Items in this conversation:\n" + cards.join("\n") : "");
    const recent = this.turns.slice(-k).filter((t) => t.text);
    // Trim: drop oldest recent turns, then the summary, then cards, until it fits.
    const fixed = () => parts.reduce((a, p) => a + p.tokens, 0) + tok(instruction);
    let keep = recent.slice();
    const recentTok = () => keep.reduce((a, t) => a + tok(t.text), 0);
    while (keep.length && fixed() + recentTok() > budget) keep.shift();
    for (const drop of ["summary", "artifact cards", "pinned facts"]) {
      if (fixed() + recentTok() <= budget) break;
      const i = parts.findIndex((p) => p.name === drop);
      if (i >= 0) parts.splice(i, 1);
    }
    const sys = parts.map((p) => p.text).join("\n\n");
    const messages = [{ role: "system", content: sys }];
    for (const t of keep) messages.push({ role: t.role, content: clip(t.text, 4000) });
    // Avoid two user messages in a row (the current instruction follows).
    if (messages.at(-1).role === "user") messages.pop();
    messages.push({ role: "user", content: instruction });
    const shown = [...parts, { name: `last ${keep.length} turns`, text: keep.map((t) => `${t.role}: ${t.text}`).join("\n"), tokens: recentTok() }, { name: "this step", text: instruction, tokens: tok(instruction) }];
    return { messages, parts: shown, total: shown.reduce((a, p) => a + p.tokens, 0), budget };
  }

  toJSON() {
    return {
      schema: "atlas-session/0.1", session_id: this.id, pinned_facts: this.pinned.map((p) => p.text),
      summary: this.summary(4), turns: this.turns,
    };
  }
}

// Pin user constraints and named things automatically (the user can remove them).
export function extractFacts(text) {
  const out = [];
  const s = String(text || "");
  for (const m of s.matchAll(/\b(?:named|called)\s+["“]?([A-Z][\w'-]+(?:\s[A-Z][\w'-]+)?)/g)) out.push(`name: ${m[1]}`);
  for (const m of s.matchAll(/\b(?:in (?:a |an )?)?([a-z]+(?:[- ][a-z]+)?) style\b/gi)) if (!/^(the|this|that|a|an|same|which|what)$/i.test(m[1])) out.push(`${m[1].toLowerCase()} style`);
  for (const m of s.matchAll(/\bremember (?:that )?([^.!?\n]{4,100})/gi)) out.push(m[1].trim());
  for (const m of s.matchAll(/\b(?:keep it|make it|always)\s+((?:under|below|less than|at most)\s+\d+\s+\w+|in [A-Z][a-z]+)\b/g)) out.push(m[0]);
  return out;
}
