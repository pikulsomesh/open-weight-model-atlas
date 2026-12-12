// Residency manager for the browser: which models are in memory, which are on disk, and
// what gets swapped (contract: docs/hotswap_contract.md §4).
//
// - The router model is loaded at page open and never unloaded.
// - Every other model loads in its own Web Worker when a step needs it. Unloading
//   terminates the worker, so its WebAssembly heap really goes back to the system.
// - Policy "group" (default): at most one resident model per group (text, speech,
//   vision, generation), then least-recently-used eviction under the memory budget.
//   Policy "lru": budget only.
// - Prefetch level 1 downloads a model's weight files into the browser cache (disk, no
//   memory). Level 2 ("warm") loads it into memory ahead of time if it fits without
//   evicting anything. Both are driven by the plan's next step and by predicted routes.

const CACHE = "transformers-cache"; // the cache transformers.js reads (same key: resolve URL)
const HF = "https://huggingface.co";

export class BrowserEngine {
  constructor({ cdn, onEvent = () => {}, onProgress = () => {} }) {
    this.cdn = cdn;
    this.res = new Map();      // id -> {model, worker, device, dtype, bytes, loadMs, lastUsed, pinned, tokPerSec, cold}
    this.loading = new Map();  // id -> Promise
    this.sizes = {};           // id -> {mb, bytes, dtype, files:[paths], source}
    this.cached = new Set();   // ids whose weight files are all in the browser cache
    this.budgetMb = 1024;
    this.policy = "group";
    this.hasWebGPU = false;
    this.libVersion = null;
    this.log = [];             // swap log: {t, action, model, ms, detail}
    this.onEvent = onEvent; this.onProgress = onProgress;
    this.seq = 0;
  }

  event(action, model, extra = {}) {
    const e = { t: Date.now(), action, model: model?.label || model, id: model?.id, ...extra };
    this.log.push(e); if (this.log.length > 60) this.log.shift();
    this.onEvent(e);
  }

  deviceFor(m) { return this.hasWebGPU && m.prefer_device !== "wasm" ? "webgpu" : "wasm"; }
  usedMb(exceptPinned = false) { return [...this.res.values()].filter((r) => !(exceptPinned && r.pinned)).reduce((a, r) => a + r.bytes / 1048576, 0); }
  sizeMb(m, estimate) { return this.sizes[m.id]?.mb ?? estimate(m, this.hasWebGPU); }

  // ---------- one worker per model ----------
  spawn(m) {
    const w = new Worker(`worker.js?cdn=${encodeURIComponent(this.cdn)}`, { type: "module" });
    const pending = new Map();
    let ready; const readyP = new Promise((r) => (ready = r));
    w.onmessage = (e) => {
      const msg = e.data;
      if (msg.type === "ready") { this.libVersion = msg.version; return ready(); }
      if (msg.type === "progress") return this.onProgress(m, msg);
      const id = msg.runId ?? msg.key;
      const p = pending.get(id);
      if (msg.type === "token") return p?.onToken?.(msg.text);
      if (!p) return;
      pending.delete(id);
      msg.type === "error" ? p.reject(new Error(msg.message)) : p.resolve(msg);
    };
    w.onerror = (e) => { for (const p of pending.values()) p.reject(new Error(e.message || "worker crashed")); pending.clear(); };
    const call = async (msg, onToken) => {
      await readyP;
      return new Promise((resolve, reject) => { pending.set(msg.runId ?? msg.key, { resolve, reject, onToken }); w.postMessage(msg); });
    };
    return { w, call, kill: () => { w.terminate(); for (const p of pending.values()) p.reject(new Error("model unloaded")); pending.clear(); } };
  }

  async ensure(m, { estimate, pinned = false, reason = "needed now" } = {}) {
    if (this.res.has(m.id)) { const r = this.res.get(m.id); r.lastUsed = Date.now(); return { entry: r, hit: true, evicted: [] }; }
    if (this.loading.has(m.id)) return this.loading.get(m.id);
    const p = this._load(m, { estimate, pinned, reason }).finally(() => this.loading.delete(m.id));
    this.loading.set(m.id, p);
    return p;
  }

  async _load(m, { estimate, pinned, reason }) {
    const need = this.sizeMb(m, estimate);
    const evicted = pinned ? [] : this.makeRoom(m, need);
    const fromCache = this.cached.has(m.id);
    let device = this.deviceFor(m);
    const t0 = performance.now();
    const attempt = async (dev) => {
      const wk = this.spawn(m);
      const dtype = m.dtype[dev];
      try {
        const res = await wk.call({ type: "load", key: m.id, model: m.id, task: m.task, device: dev, dtype, device_map: dev === "webgpu" ? m.device_map : undefined, extra: { speaker_embeddings: m.speaker_embeddings } });
        return { wk, res };
      } catch (e) { wk.kill(); throw e; }
    };
    const withRetry = (dev) => attempt(dev).catch(async (e) => { if (!/\(\d{3}\)|fetch|network/i.test(e.message)) throw e; await new Promise((r) => setTimeout(r, 1500)); return attempt(dev); });
    let got; let fallback = null;
    try { got = await withRetry(device); }
    catch (err) {
      if (device !== "webgpu" || m.requires_webgpu) throw err;
      fallback = `WebGPU failed (${err.message}), using WebAssembly`;
      device = "wasm"; got = await withRetry(device);
    }
    const entry = { model: m, worker: got.wk, device, dtype: got.res.dtype, bytes: got.res.bytes || need * 1048576, loadMs: got.res.loadMs, lastUsed: Date.now(), pinned, tokPerSec: null, fallback, fromCache };
    this.res.set(m.id, entry);
    this.cached.add(m.id);
    this.event(pinned ? "load (router)" : "load", m, { ms: performance.now() - t0, detail: `${fromCache ? "from browser cache" : "downloaded"}; ${reason}` });
    return { entry, hit: false, evicted, fromCache };
  }

  // Free memory for `need` MB: same-group resident first (policy "group"), then LRU.
  makeRoom(m, need) {
    const evicted = [];
    const evict = (r, why) => { this.unload(r.model.id, why); evicted.push(r.model.label); };
    if (this.policy === "group") {
      for (const r of [...this.res.values()]) if (!r.pinned && r.model.group === m.group && r.model.id !== m.id) evict(r, `same group (${m.group}) as ${m.label}`);
    }
    const lru = [...this.res.values()].filter((r) => !r.pinned).sort((a, b) => a.lastUsed - b.lastUsed);
    while (this.usedMb() + need > this.budgetMb && lru.length) evict(lru.shift(), `over the ${this.budgetMb} MB budget`);
    return evicted;
  }

  unload(id, why = "unloaded by you") {
    const r = this.res.get(id);
    if (!r || r.pinned) return false;
    r.worker.kill();
    this.res.delete(id);
    this.event("unload", r.model, { detail: why });
    return true;
  }

  async enforceBudget() { const lru = [...this.res.values()].filter((r) => !r.pinned).sort((a, b) => a.lastUsed - b.lastUsed); while (this.usedMb() > this.budgetMb && lru.length) this.unload(lru.shift().model.id, `budget lowered to ${this.budgetMb} MB`); }

  async run(m, task, input, options = {}, onToken) {
    const r = this.res.get(m.id);
    if (!r) throw new Error(`${m.label} is not loaded`);
    r.lastUsed = Date.now();
    const res = await r.worker.call({ type: "run", runId: ++this.seq, task, input, options }, onToken);
    if (res.tokPerSec) r.tokPerSec = res.tokPerSec;
    return res;
  }
  stop() { for (const r of this.res.values()) r.worker.w.postMessage({ type: "stop" }); }

  // ---------- sizes and the disk cache ----------
  suffixFor(dtype) { return { q4: "_q4", q4f16: "_q4f16", q8: "_quantized", int8: "_int8", uint8: "_uint8", fp16: "_fp16", fp32: "" }[dtype] ?? `_${dtype}`; }

  async fetchSize(m, estimate) {
    const dev = this.deviceFor(m);
    const dtype = m.dtype[dev];
    try {
      const r = await fetch(`${HF}/api/models/${m.id}/tree/main/onnx`);
      if (!r.ok) throw new Error(r.status);
      const files = await r.json();
      const want = (base, part) => {
        const dt = typeof dtype === "string" ? dtype : (dtype[part] ?? "fp32");
        const sfx = this.suffixFor(dt);
        if (sfx === "") return !/_(q4|q4f16|quantized|int8|uint8|fp16|bnb4)$/.test(base);
        return base.endsWith(sfx);
      };
      const names = files.map((f) => f.path.replace(/^onnx\//, ""));
      const hasMerged = names.some((n) => n.startsWith("decoder_model_merged"));
      const pick = files.filter((f) => {
        const n = f.path.replace(/^onnx\//, "");
        const base = n.replace(/\.onnx(_data(_\d+)?)?$/, "");
        const part = base.replace(/_(q4f16|q4|quantized|int8|uint8|fp16|bnb4)$/, "");
        if (!want(base, part)) return false;
        if (hasMerged && /^decoder_(model|with_past_model)(_|$)/.test(base) && !base.startsWith("decoder_model_merged")) return false;
        return true;
      });
      const bytes = pick.reduce((a, f) => a + (f.lfs?.size ?? f.size ?? 0), 0);
      if (!bytes) throw new Error("no matching files");
      this.sizes[m.id] = { mb: bytes / 1048576, bytes, dtype: typeof dtype === "string" ? dtype : "mixed", files: pick.map((f) => f.path), source: "published" };
    } catch {
      this.sizes[m.id] = { mb: estimate(m, this.hasWebGPU), dtype: typeof dtype === "string" ? dtype : "mixed", files: null, source: "predicted" };
    }
    await this.checkCached(m);
  }

  async checkCached(m) {
    const files = this.sizes[m.id]?.files;
    if (!files?.length || typeof caches === "undefined") return false;
    try {
      const c = await caches.open(CACHE);
      for (const f of files) if (!(await c.match(`${HF}/${m.id}/resolve/main/${f}`))) { this.cached.delete(m.id); return false; }
      this.cached.add(m.id); return true;
    } catch { return false; }
  }

  // Level 1: weights to disk only. Small files (config, tokenizer) come with the first load.
  async prefetch(m, reason) {
    if (this.cached.has(m.id) || this.res.has(m.id) || !this.sizes[m.id]?.files) return false;
    const t0 = performance.now();
    this.event("prefetch start", m, { detail: reason });
    try {
      const c = await caches.open(CACHE);
      for (const f of this.sizes[m.id].files) {
        const url = `${HF}/${m.id}/resolve/main/${f}`;
        if (await c.match(url)) continue;
        const r = await fetch(url);
        if (!r.ok) throw new Error(`HTTP ${r.status}`);
        await c.put(url, r);
      }
      this.cached.add(m.id);
      this.event("prefetched to disk", m, { ms: performance.now() - t0, detail: reason });
      return true;
    } catch (e) {
      this.event("prefetch failed", m, { detail: e.message });
      return false;
    }
  }

  // Level 2: load into memory now if it fits without evicting anything.
  async warm(m, estimate, reason) {
    if (this.res.has(m.id) || this.loading.has(m.id)) return false;
    if (m.requires_webgpu && !this.hasWebGPU) return false;
    const need = this.sizeMb(m, estimate);
    const sameGroup = this.policy === "group" && [...this.res.values()].some((r) => !r.pinned && r.model.group === m.group);
    if (sameGroup || this.usedMb() + need > this.budgetMb) return false;
    await this.ensure(m, { estimate, reason: `warmed ahead: ${reason}` });
    return true;
  }

  async clearCache() { if (typeof caches !== "undefined") await caches.delete(CACHE); this.cached = new Set([...this.res.keys()]); }
}

// Local kit backend: same page, models run on the user's own machine through the
// kit's HTTP API (docs/hotswap_contract.md §6).
export class KitEngine {
  constructor(base) { this.base = base.replace(/\/$/, ""); }
  async status() {
    const r = await fetch(`${this.base}/atlas/status`, { signal: AbortSignal.timeout(2500) });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    return r.json();
  }
  async chat({ sessionId, messages, attachments = [], model = "auto", onToken, onEvent }) {
    const body = { model, messages, stream: !!(onToken || onEvent), atlas: { session_id: sessionId, attachments } };
    const r = await fetch(`${this.base}/v1/chat/completions`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    if (!r.ok) throw new Error(`local kit: HTTP ${r.status} ${await r.text()}`);
    if (!body.stream) return r.json();
    // Server-sent events: data: {choices:[{delta:{content}}], atlas?}
    const reader = r.body.getReader(); const dec = new TextDecoder();
    let buf = ""; let text = ""; let atlas = null;
    for (;;) {
      const { value, done } = await reader.read(); if (done) break;
      buf += dec.decode(value, { stream: true });
      let i;
      while ((i = buf.indexOf("\n\n")) >= 0) {
        const line = buf.slice(0, i).replace(/^data:\s*/, ""); buf = buf.slice(i + 2);
        if (!line || line === "[DONE]") continue;
        try {
          const j = JSON.parse(line);
          const d = j.choices?.[0]?.delta?.content; if (d) { text += d; onToken?.(d); }
          if (j.atlas?.event) onEvent?.(j.atlas.event); else if (j.atlas) atlas = j.atlas;
        } catch { /* keep-alive or partial */ }
      }
    }
    return { choices: [{ message: { role: "assistant", content: text } }], atlas };
  }
  artifactUrl(session, id) { return `${this.base}/atlas/artifact/${encodeURIComponent(session)}/${encodeURIComponent(id)}`; }
}
