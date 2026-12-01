// Live in-browser demo. Static page, no backend: models are fetched from the
// Hugging Face Hub on demand and run in a Web Worker via transformers.js.
import { ruleRoute, embeddingRoute, pickModel, estimateMb, EXAMPLES } from "./router.js";

const CFG = window.ATLAS_CONFIG || { anonymous: true, repoUrl: "", issueUrl: "" };
const $ = (id) => document.getElementById(id);
const fmtMb = (b) => (b / 1048576).toFixed(b > 1048576 * 100 ? 0 : 1) + " MB";
const fmtMs = (ms) => (ms >= 1000 ? (ms / 1000).toFixed(1) + " s" : Math.round(ms) + " ms");
const ev = (kind) => `<span class="ev ${kind}">${kind.toUpperCase()}</span>`;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

const state = {
  catalog: [], runtime: null, routesInfo: {},
  hasWebGPU: false, gpuInfo: null,
  sizes: {},                 // id -> {mb, files} from Hub API (PUBLISHED)
  loaded: new Map(),         // id -> {model, device, dtype, bytes, loadMs, lastUsed, tokPerSec}
  budgetMb: 1024,
  audio: null, image: null,  // pending attachments
  pending: new Map(),        // request id -> {resolve, reject, onToken}
  lastMeasurement: null,
  exampleEmb: null,          // embedding router cache
};

// ---------- worker plumbing ----------
let worker;
let seq = 0;
let workerReady;
function startWorker() {
  let ready; workerReady = new Promise((r) => (ready = r));
  worker = new Worker(`worker.js?cdn=${encodeURIComponent(state.runtime.cdn)}`, { type: "module" });
  worker.onmessage = (e) => {
    const m = e.data;
    if (m.type === "ready") { state.libVersion = m.version; ready(); renderDevice(); return; }
    if (m.type === "progress") return onProgress(m);
    const id = m.runId ?? m.key;
    const p = state.pending.get(id);
    if (m.type === "token") return p?.onToken?.(m.text);
    if (!p) return;
    state.pending.delete(id);
    m.type === "error" ? p.reject(new Error(m.message)) : p.resolve(m);
  };
}
// A fresh worker gets a fresh WebAssembly heap. Disposing models frees their
// sessions but the wasm32 heap never shrinks, so after several large models it
// can abort; restarting the worker is the reliable way to give memory back.
async function restartWorker() {
  worker.terminate();
  for (const p of state.pending.values()) p.reject(new Error("worker restarted"));
  state.pending.clear();
  state.loaded.clear();
  state.exampleEmb = null;
  startWorker();
  await workerReady;
  renderLoaded(); renderCatalog(); renderDevice();
}
const isAbort = (e) => /Aborted|out of memory|memory access out of bounds|RangeError/i.test(String(e?.message || e));

// The worker sets its message handler only after the runtime import finishes,
// so anything posted earlier (e.g. right after a restart) would be dropped.
async function call(msg, onToken) {
  await workerReady;
  return new Promise((resolve, reject) => {
    state.pending.set(msg.runId ?? msg.key, { resolve, reject, onToken });
    worker.postMessage(msg);
  });
}

// ---------- device ----------
async function detectDevice() {
  if (navigator.gpu) {
    try {
      const adapter = await navigator.gpu.requestAdapter();
      if (adapter) {
        state.hasWebGPU = true;
        const info = adapter.info || (adapter.requestAdapterInfo ? await adapter.requestAdapterInfo() : {});
        state.gpuInfo = [info.vendor, info.architecture, info.description].filter(Boolean).join(" · ") || "available";
        state.gpuShaderF16 = adapter.features.has("shader-f16");
      }
    } catch { /* no WebGPU */ }
  }
  const devMem = navigator.deviceMemory; // GB, coarse, capped at 8, Chromium only
  state.budgetMb = Math.min(4096, Math.max(512, Math.round(((devMem || 4) * 1024 * 0.25) / 128) * 128));
}

async function renderDevice() {
  const rows = [];
  rows.push(["Compute backend", state.hasWebGPU ? `WebGPU (${esc(state.gpuInfo)})${state.gpuShaderF16 ? "" : ", no fp16 shaders"}` : "WebAssembly (CPU). WebGPU not available in this browser.", "measured"]);
  rows.push(["CPU threads", `${navigator.hardwareConcurrency ?? "unknown"}${window.crossOriginIsolated ? ", multi-threaded WebAssembly on" : ", WebAssembly limited to one thread (page not cross-origin isolated)"}`, "measured"]);
  rows.push(["Device memory", navigator.deviceMemory ? `about ${navigator.deviceMemory} GB (browsers round this coarsely on purpose)` : "not reported by this browser", "measured"]);
  if (navigator.storage?.estimate) {
    const est = await navigator.storage.estimate();
    rows.push(["Disk used by this site", `${fmtMb(est.usage || 0)} of ${fmtMb(est.quota || 0)} allowed (cached model files)`, "measured"]);
  }
  const loadedBytes = [...state.loaded.values()].reduce((a, l) => a + l.bytes, 0);
  rows.push(["Model weights in memory", `${fmtMb(loadedBytes)} (${state.loaded.size} model${state.loaded.size === 1 ? "" : "s"}); runtime overhead comes on top`, "estimated"]);
  if (performance.memory) rows.push(["Page JS heap", `${fmtMb(performance.memory.usedJSHeapSize)} (excludes the model worker and GPU memory)`, "measured"]);
  rows.push(["Runtime", `transformers.js ${esc(state.libVersion || state.runtime?.version || "")}`, "measured"]);
  $("device").innerHTML = rows.map(([k, v, e]) => `<dt>${k} ${ev(e)}</dt><dd>${v}</dd>`).join("");
}

// ---------- catalog and sizes ----------
function suffixFor(dtype) {
  return { q4: "_q4", q4f16: "_q4f16", q8: "_quantized", int8: "_int8", uint8: "_uint8", fp16: "_fp16", fp32: "" }[dtype] ?? `_${dtype}`;
}
function deviceFor(m) { return state.hasWebGPU && m.prefer_device !== "wasm" ? "webgpu" : "wasm"; }

async function fetchSize(m) {
  const dtype = m.dtype[deviceFor(m)];
  const sfx = suffixFor(dtype);
  try {
    const r = await fetch(`https://huggingface.co/api/models/${m.id}/tree/main/onnx`);
    if (!r.ok) throw new Error(r.status);
    const files = await r.json();
    const names = files.map((f) => f.path.replace(/^onnx\//, ""));
    const hasMerged = names.some((n) => n.startsWith("decoder_model_merged"));
    const pick = files.filter((f) => {
      const n = f.path.replace(/^onnx\//, "");
      const base = n.replace(/\.onnx(_data(_\d+)?)?$/, "");
      if (!base.endsWith(sfx) && !(sfx === "" && !/_[a-z0-9]+$/.test(base))) return false;
      if (sfx === "" && /_(q4|q4f16|quantized|int8|uint8|fp16|bnb4)$/.test(base)) return false;
      if (hasMerged && /^decoder_(model|with_past_model)(_|$)/.test(base) && !base.startsWith("decoder_model_merged")) return false;
      return true;
    });
    const bytes = pick.reduce((a, f) => a + (f.lfs?.size ?? f.size ?? 0), 0);
    if (!bytes) throw new Error("no matching files");
    state.sizes[m.id] = { mb: bytes / 1048576, bytes, dtype, source: "published" };
  } catch {
    state.sizes[m.id] = { mb: estimateMb(m, state.hasWebGPU), dtype, source: "estimated" };
  }
}

function renderCatalog() {
  $("catalog").querySelector("tbody").innerHTML = state.catalog.map((m) => {
    const s = state.sizes[m.id];
    const size = s ? `${Math.round(s.mb)} MB ${ev(s.source)} <span class="muted small">${esc(s.dtype)}</span>` : "…";
    return `<tr><td>${esc(state.routesInfo[m.route] || m.route)}</td>
      <td><a href="https://huggingface.co/${esc(m.id)}" target="_blank" rel="noopener">${esc(m.label)}</a></td>
      <td>${m.params_b >= 0.1 ? m.params_b.toFixed(2) + "B" : Math.round(m.params_b * 1000) + "M"}</td>
      <td>${esc(m.license)}</td><td>${size}</td>
      <td>${state.loaded.has(m.id) ? '<span class="muted">loaded</span>' : m.requires_webgpu && !state.hasWebGPU ? '<span class="muted small" title="' + esc(m.note || "") + '">needs WebGPU</span>' : `<button type="button" data-load="${esc(m.id)}">Load</button>`}</td></tr>`;
  }).join("");
  const sel = $("route-mode");
  if (sel.options.length === 1) {
    for (const m of state.catalog) sel.add(new Option(`${m.label} (${m.route})`, m.id));
    sel.add(new Option("Auto, embedding router (MiniLM)", "auto-emb"), 1);
  }
}

// ---------- loading / unloading ----------
let progress = { key: null };
function onProgress(m) {
  if (progress.key !== m.key) return;
  progress.files[m.file] = [m.fileLoaded, m.fileTotal];
  const [l, t] = Object.values(progress.files).reduce(([a, b], [x, y]) => [a + x, b + y], [0, 0]);
  $("progress").hidden = false;
  $("progress-bar").style.width = (t ? (100 * l) / t : 0) + "%";
  $("progress-text").textContent = `Downloading ${progress.label}: ${fmtMb(l)} of ${fmtMb(t)} (cached after first time)`;
}

async function ensureLoaded(m) {
  if (state.loaded.has(m.id)) return state.loaded.get(m.id);
  const need = state.sizes[m.id]?.mb ?? estimateMb(m, state.hasWebGPU);
  const evicted = await enforceBudget(need, m.id);
  let device = deviceFor(m);
  progress = { key: m.id, label: m.label, files: {} };
  let res;
  const loadOnce = (dev) => call({ type: "load", key: m.id, model: m.id, task: m.task, device: dev, dtype: m.dtype[dev] });
  // One retry for transient network errors before falling back to another backend.
  const loadRetry = (dev) => loadOnce(dev).catch(async (e) => { if (!/\(\d{3}\)|fetch|network/i.test(e.message)) throw e; await new Promise((r) => setTimeout(r, 1500)); progress.files = {}; return loadOnce(dev); });
  try {
    res = await loadRetry(device);
  } catch (err) {
    if (device !== "webgpu") throw err;
    device = "wasm"; // WebGPU failed (driver, missing fp16, ...): retry on CPU
    progress.files = {};
    res = await loadRetry(device);
    res.fallback = `WebGPU failed (${err.message}), using WebAssembly`;
  }
  $("progress").hidden = true;
  const entry = { model: m, device, dtype: res.dtype, bytes: res.bytes, loadMs: res.loadMs, lastUsed: Date.now(), tokPerSec: null, evicted, fallback: res.fallback };
  state.loaded.set(m.id, entry);
  renderLoaded(); renderCatalog(); renderDevice();
  return entry;
}

// Unload least recently used models until `extraMb` more fits the budget.
async function enforceBudget(extraMb = 0, keep = null) {
  const evicted = [];
  let used = [...state.loaded.values()].reduce((a, l) => a + l.bytes / 1048576, 0);
  const lru = [...state.loaded.values()].filter((l) => l.model.id !== keep).sort((a, b) => a.lastUsed - b.lastUsed);
  while (used + extraMb > state.budgetMb && lru.length) {
    const victim = lru.shift();
    await unload(victim.model.id);
    evicted.push(victim.model.label);
    used -= victim.bytes / 1048576;
  }
  return evicted;
}

async function unload(id) {
  await call({ type: "unload", key: id });
  state.loaded.delete(id);
  state.exampleEmb = id === "Xenova/all-MiniLM-L6-v2" ? null : state.exampleEmb;
  if (!state.loaded.size) await restartWorker(); // nothing loaded: hand the whole heap back
  renderLoaded(); renderCatalog(); renderDevice();
}

function renderLoaded() {
  const tb = $("loaded").querySelector("tbody");
  if (!state.loaded.size) { tb.innerHTML = '<tr class="empty"><td colspan="6" class="muted">Nothing loaded yet.</td></tr>'; }
  else tb.innerHTML = [...state.loaded.values()].map((l) => `<tr>
      <td>${esc(l.model.label)}</td><td>${l.device === "webgpu" ? "WebGPU" : "WASM"} · ${esc(l.dtype)}</td>
      <td>${fmtMb(l.bytes)}</td><td>${fmtMs(l.loadMs)}</td>
      <td>${l.tokPerSec ? l.tokPerSec.toFixed(1) + " tok/s" : "–"}</td>
      <td><button type="button" data-unload="${esc(l.model.id)}">Unload</button></td></tr>`).join("");
  const used = [...state.loaded.values()].reduce((a, l) => a + l.bytes / 1048576, 0);
  $("budget-bar").style.width = Math.min(100, (100 * used) / state.budgetMb) + "%";
  $("budget-bar").classList.toggle("over", used > state.budgetMb);
}

// ---------- routing ----------
async function embedRoute(text) {
  const mini = state.catalog.find((m) => m.id === "Xenova/all-MiniLM-L6-v2");
  await ensureLoaded(mini);
  if (!state.exampleEmb) state.exampleEmb = await embedVectors(mini, Object.keys(EXAMPLES));
  const q = (await call({ type: "run", key: mini.id, runId: ++seq, task: "feature-extraction", input: { sentences: [text], raw: true }, options: {} })).out.vectors[0];
  return embeddingRoute(q, state.exampleEmb);
}
async function embedVectors(mini, routes) {
  const out = {};
  for (const r of routes) {
    const res = await call({ type: "run", key: mini.id, runId: ++seq, task: "feature-extraction", input: { sentences: EXAMPLES[r], raw: true }, options: {} });
    out[r] = res.out.vectors;
  }
  return out;
}

async function decide(text) {
  const mode = $("route-mode").value;
  let r;
  if (state.audio) r = { route: "transcribe", why: "audio attached" };
  else if (state.image) r = { route: "classify-image", why: "image attached" };
  else if (mode !== "auto" && mode !== "auto-emb") {
    const m = state.catalog.find((x) => x.id === mode);
    if (m.requires_webgpu && !state.hasWebGPU) throw new Error(`${m.label} needs WebGPU, which this browser does not offer. Pick another model or use Auto.`);
    return { route: m.route, why: "chosen by you", model: m, modelWhy: "chosen by you" };
  } else if (mode === "auto-emb") r = await embedRoute(text);
  else r = ruleRoute(text);
  const pm = pickModel(r.route, state.catalog, { budgetMb: state.budgetMb, loaded: state.loaded, sizes: state.sizes, hasWebGPU: state.hasWebGPU });
  return { ...r, model: pm.model, modelWhy: pm.why };
}

// ---------- running ----------
async function runRequest(retried = false) {
  if (retried instanceof Event) retried = false;
  const text = $("prompt").value.trim();
  if (!text && !state.audio && !state.image) return;
  $("run").disabled = true; $("stop").disabled = false;
  $("output-panel").hidden = false; $("share").hidden = true;
  $("output").textContent = ""; $("run-stats").innerHTML = ""; $("think").hidden = true; $("think-text").textContent = "";
  try {
    const d = await decide(text);
    $("decision").hidden = false;
    $("decision-body").innerHTML = `<p><strong>${esc(state.routesInfo[d.route] || d.route)}</strong>: ${esc(d.why)}.</p>
      <p>Model: <strong>${esc(d.model.label)}</strong>. ${esc(d.modelWhy)}.</p>`;
    $("out-model").textContent = `· ${d.model.label}`;
    const wasLoaded = state.loaded.has(d.model.id);
    const entry = await ensureLoaded(d.model);
    if (entry.evicted?.length) $("decision-body").innerHTML += `<p class="muted">Unloaded to make room: ${esc(entry.evicted.join(", "))}.</p>`;
    if (entry.fallback) $("decision-body").innerHTML += `<p class="muted">${esc(entry.fallback)}.</p>`;
    entry.lastUsed = Date.now();
    const res = await execute(d.model, text);
    if (res.tokPerSec) entry.tokPerSec = res.tokPerSec;
    renderLoaded();
    const stats = [];
    if (!wasLoaded) stats.push(`load ${fmtMs(entry.loadMs)}`);
    if (res.firstTokenMs != null) stats.push(`first token ${fmtMs(res.firstTokenMs)}`);
    if (res.tokPerSec) stats.push(`${res.tokPerSec.toFixed(1)} tokens/s (${res.nTokens} tokens)`);
    stats.push(`total ${fmtMs(res.totalMs)}`);
    $("run-stats").innerHTML = `${ev("measured")} on this device, ${entry.device === "webgpu" ? "WebGPU" : "WebAssembly"} · ${esc(entry.dtype)}: ${stats.join(" · ")}`;
    state.lastMeasurement = {
      schema: "atlas-browser-measurement/0.1", evidence: "MEASURED (community, browser)",
      model: d.model.id, task: d.model.task, backend: entry.device, dtype: entry.dtype,
      runtime: `transformers.js ${state.libVersion}`, load_ms: Math.round(entry.loadMs),
      first_token_ms: res.firstTokenMs && Math.round(res.firstTokenMs), tok_per_s: res.tokPerSec && +res.tokPerSec.toFixed(2),
      new_tokens: res.nTokens, total_ms: Math.round(res.totalMs), cold_load: !wasLoaded,
      device: { gpu: state.gpuInfo, threads: navigator.hardwareConcurrency, wasm_threads: window.crossOriginIsolated, device_memory_gb: navigator.deviceMemory ?? null, ua: navigator.userAgentData?.platform || navigator.platform },
      date: new Date().toISOString().slice(0, 10),
    };
    renderShare();
  } catch (err) {
    if (isAbort(err) && !retried) {
      // The WebAssembly heap ran out: start a fresh worker and try once more.
      await restartWorker();
      return await runRequest(true);
    }
    $("output").innerHTML = `<p class="error">Something went wrong: ${esc(err.message)}</p>`;
    $("progress").hidden = true;
  } finally {
    $("run").disabled = false; $("stop").disabled = true;
    renderDevice();
  }
}

async function execute(m, text) {
  const runId = ++seq;
  const out = $("output");
  if (m.task === "text-generation") {
    const sys = m.route === "code" ? "You are a concise coding assistant." : "You are a helpful, concise assistant.";
    let buf = "";
    const res = await call({ type: "run", key: m.id, runId, task: m.task, input: { messages: [{ role: "system", content: sys }, { role: "user", content: text }] }, options: { max_new_tokens: m.max_new_tokens ?? 384 } },
      (t) => { buf += t; showText(buf); });
    showText(res.out || buf, true);
    return res;
  }
  if (m.task === "summarization") {
    const body = text.replace(/^\s*(please\s+)?(summari[sz]e|tl;?dr|give me the key points)[^:\n]*:?\s*/i, "");
    let buf = "";
    const res = await call({ type: "run", key: m.id, runId, task: m.task, input: { text: body }, options: { max_new_tokens: 160 } }, (t) => { buf += t; out.textContent = buf; });
    out.textContent = res.out;
    return res;
  }
  if (m.task === "feature-extraction") {
    const sentences = text.split("\n").map((s) => s.trim()).filter(Boolean).filter((s, i) => !(i === 0 && /compare|similar/i.test(s) && s.endsWith(":")));
    if (sentences.length < 2) throw new Error("put at least two sentences on separate lines");
    const res = await call({ type: "run", key: m.id, runId, task: m.task, input: { sentences }, options: {} });
    const { sims } = res.out;
    out.innerHTML = `<table class="sims"><tr><th></th>${sentences.map((_, i) => `<th>${i + 1}</th>`).join("")}</tr>${sentences.map((s, i) =>
      `<tr><th title="${esc(s)}">${i + 1}. ${esc(s.slice(0, 50))}</th>${sims[i].map((v) => `<td style="--v:${Math.max(0, v)}">${v.toFixed(2)}</td>`).join("")}</tr>`).join("")}</table>
      <p class="muted small">Cosine similarity of sentence embeddings (1 = same meaning).</p>`;
    return res;
  }
  if (m.task === "automatic-speech-recognition") {
    const audio = await decodeAudio(state.audio);
    const res = await call({ type: "run", key: m.id, runId, task: m.task, input: { audio }, options: {} });
    out.textContent = res.out;
    clearAttachments();
    return res;
  }
  if (m.task === "image-classification") {
    const res = await call({ type: "run", key: m.id, runId, task: m.task, input: { image: state.image }, options: {} });
    out.innerHTML = res.out.map((p) => `<div class="bar"><span>${esc(p.label)}</span><div style="width:${(100 * p.score).toFixed(1)}%"></div><em>${(100 * p.score).toFixed(1)}%</em></div>`).join("");
    clearAttachments();
    return res;
  }
  throw new Error("unsupported task");
}

// Qwen3 streams <think>...</think> before its answer: show it separately.
function showText(s, final) {
  const m = s.match(/^\s*<think>([\s\S]*?)(<\/think>|$)([\s\S]*)$/);
  if (m) {
    $("think").hidden = false; $("think-text").textContent = m[1].trim();
    if (!final && !m[2]) $("think").open = true;
    $("output").textContent = m[3].trim();
  } else $("output").textContent = s.replace(/<\/?think>/g, "");
}

async function decodeAudio(blob) {
  const ctx = new AudioContext({ sampleRate: 16000 });
  const buf = await ctx.decodeAudioData(await blob.arrayBuffer());
  const ch = buf.numberOfChannels > 1 ? buf.getChannelData(0).map((x, i) => (x + buf.getChannelData(1)[i]) / 2) : buf.getChannelData(0);
  ctx.close();
  return ch;
}

// ---------- attachments, recording, sharing ----------
function clearAttachments() {
  state.audio = state.image = null; $("audio").value = ""; $("image").value = ""; $("attach").textContent = "";
}
let rec;
async function toggleRecord() {
  if (rec?.state === "recording") { rec.stop(); return; }
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const chunks = [];
  rec = new MediaRecorder(stream);
  rec.ondataavailable = (e) => chunks.push(e.data);
  rec.onstop = () => {
    stream.getTracks().forEach((t) => t.stop());
    state.audio = new Blob(chunks, { type: rec.mimeType }); state.image = null;
    $("attach").textContent = "Recorded audio attached"; $("record").textContent = "Record";
  };
  rec.start(); $("record").textContent = "Stop recording";
}

function renderShare() {
  $("share").hidden = false;
  const a = $("share-issue");
  if (CFG.issueUrl) {
    const body = "Browser measurement from the live demo (opt-in, no prompt included):\n\n```json\n" + JSON.stringify(state.lastMeasurement, null, 2) + "\n```";
    a.href = `${CFG.issueUrl}?labels=browser-measurement&title=${encodeURIComponent("Browser measurement: " + state.lastMeasurement.model)}&body=${encodeURIComponent(body)}`;
    a.hidden = false;
  }
}

// ---------- init ----------
async function init() {
  const data = await (await fetch("../data/demo_models.json")).json();
  state.catalog = data.models; state.runtime = data.runtime; state.routesInfo = data.routes;
  await detectDevice();
  startWorker();
  $("budget").value = state.budgetMb;
  const setBudget = () => {
    state.budgetMb = +$("budget").value;
    $("budget-val").textContent = `${state.budgetMb} MB`;
    $("budget-note").textContent = "Least recently used models are unloaded when a new one would go over this. " +
      (navigator.deviceMemory ? `Default is a quarter of the ${navigator.deviceMemory} GB your browser reports.` : "Your browser does not report memory, so the default assumes 4 GB.");
    renderLoaded();
  };
  $("budget").oninput = setBudget; $("budget").onchange = () => enforceBudget(); setBudget();
  renderDevice(); renderCatalog();
  await Promise.all(state.catalog.map(fetchSize));
  renderCatalog();

  $("examples").innerHTML = "Try: " + Object.entries(EXAMPLES).map(([r, ex]) => `<button type="button" class="chip" data-ex="${esc(ex[0])}">${esc(state.routesInfo[r] || r)}</button>`).join("");
  document.addEventListener("click", async (e) => {
    const t = e.target.closest("button"); if (!t) return;
    if (t.dataset.ex) { $("prompt").value = t.dataset.ex; clearAttachments(); }
    if (t.dataset.unload) await unload(t.dataset.unload);
    if (t.dataset.load) {
      t.disabled = true;
      try { await ensureLoaded(state.catalog.find((m) => m.id === t.dataset.load)); }
      catch (err) { alertInline(err); $("progress").hidden = true; }
    }
  });
  $("run").onclick = runRequest;
  $("prompt").addEventListener("keydown", (e) => { if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) runRequest(); });
  $("stop").onclick = () => worker.postMessage({ type: "stop" });
  $("record").onclick = () => toggleRecord().catch(alertInline);
  $("audio").onchange = (e) => { state.audio = e.target.files[0] || null; state.image = null; $("image").value = ""; $("attach").textContent = state.audio ? `Audio: ${state.audio.name}` : ""; };
  $("image").onchange = (e) => { state.image = e.target.files[0] || null; state.audio = null; $("audio").value = ""; $("attach").textContent = state.image ? `Image: ${state.image.name}` : ""; };
  $("copy-result").onclick = () => navigator.clipboard.writeText(JSON.stringify(state.lastMeasurement, null, 2));
  $("clear-cache").onclick = async () => { await caches.delete("transformers-cache"); renderDevice(); };
  if (CFG.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(CFG.repoUrl)}">Source code</a>.`);
  const want = new URLSearchParams(location.hash.slice(1)).get("model");
  const pre = want && state.catalog.find((m) => m.atlas_model_id === want || m.id === want);
  if (pre) { $("route-mode").value = pre.id; $("prompt").value = EXAMPLES[pre.route]?.[0] || ""; }
  setInterval(renderDevice, 5000);
  window.__demo = state; // for automated browser tests
}

function alertInline(err) {
  $("output-panel").hidden = false;
  $("output").innerHTML = `<p class="error">${esc(err.message || err)}</p>`;
}

init();
