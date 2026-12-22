// Try it live: a static page, no backend. Only the router model loads at page open;
// every other model is fetched from the Hugging Face Hub when a step needs it, runs in its
// own Web Worker, and is swapped out when memory is needed. Contract: docs/hotswap_contract.md.
import { plan, pickModel, estimateMb, predictNext, refersToText, EXAMPLES, SCENARIOS } from "./router.js";
import { Session } from "./session.js";
import { BrowserEngine, KitEngine } from "./engine.js";

const CFG = window.ATLAS_CONFIG || { anonymous: true, repoUrl: "", issueUrl: "" };
const LIC = window.ATLAS_LIC;
const $ = (id) => document.getElementById(id);
const fmtMb = (b) => (b / 1048576).toFixed(b > 1048576 * 100 ? 0 : 1) + " MB";
const fmtMs = (ms) => (ms >= 1000 ? (ms / 1000).toFixed(1) + " s" : Math.round(ms) + " ms");
const ev = (kind) => `<span class="ev ${kind}" title="${kind.toUpperCase()}">${kind.toUpperCase()}</span>`;
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const lic = (t) => (LIC && t ? LIC.badge(t) : "");
const PREFETCH_CAP_MB = 400;

const state = {
  catalog: [], runtime: null, routesInfo: {}, groups: {}, kitOnly: {},
  hasWebGPU: false, gpuInfo: null,
  attach: null,               // {kind: "image"|"audio", blob, name}
  choice: JSON.parse(localStorage.getItem("atlas-demo-choice") || "{}"),
  routing: "auto", backend: "browser",
  routerModel: null, routerReady: false, exampleEmb: null,
  lastMeasurement: null, busy: false,
};
const session = new Session();
let engine; let kit = null;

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
  return Math.min(4096, Math.max(512, Math.round(((devMem || 4) * 1024 * 0.25) / 128) * 128));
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
  rows.push(["Model weights in memory", `${fmtMb(engine.usedMb() * 1048576)} (${engine.res.size} model${engine.res.size === 1 ? "" : "s"}, router included); runtime overhead comes on top`, "predicted"]);
  if (performance.memory) rows.push(["Page JS heap", `${fmtMb(performance.memory.usedJSHeapSize)} (excludes model workers and GPU memory)`, "measured"]);
  rows.push(["Runtime", `transformers.js ${esc(engine.libVersion || state.runtime?.version || "")}`, "measured"]);
  $("device").innerHTML = rows.map(([k, v, e]) => `<dt><span>${k}</span>${ev(e)}</dt><dd>${v}</dd>`).join("");
}

// ---------- engine side panels ----------
const label = (m) => m.label + (m.custom ? " (added by you)" : "");
function renderEngine() {
  if (state.backend === "kit" && state.kitStatus) return renderKitEngine();
  const res = [...engine.res.values()].sort((a, b) => (b.pinned - a.pinned) || (b.lastUsed - a.lastUsed));
  const loadingIds = [...engine.loading.keys()];
  $("resident").innerHTML = res.map((r) => `<li class="${r.pinned ? "pinned" : ""}">
      <span class="grp">${esc(state.groups[r.model.group] || r.model.group)}</span>
      <strong>${esc(label(r.model))}</strong>
      <span class="small muted">${fmtMb(r.bytes)} · ${r.device === "webgpu" ? "WebGPU" : "WASM"} · ${esc(r.dtype)} · loaded in ${fmtMs(r.loadMs)}${r.tokPerSec ? ` · ${r.tokPerSec.toFixed(1)} tok/s` : ""}</span>
      ${r.pinned ? '<span class="small muted">always loaded</span>' : `<button type="button" class="small" data-unload="${esc(r.model.id)}">Unload</button>`}
    </li>`).join("") + loadingIds.filter((id) => !engine.res.has(id)).map((id) => `<li class="loading"><strong>${esc(state.catalog.find((m) => m.id === id)?.label || id)}</strong> <span class="small muted">loading…</span></li>`).join("")
    || '<li class="muted">Nothing loaded yet.</li>';
  const used = engine.usedMb();
  $("budget-bar").style.width = Math.min(100, (100 * used) / engine.budgetMb) + "%";
  $("budget-bar").classList.toggle("over", used > engine.budgetMb);
  $("budget-text").innerHTML = `${Math.round(used)} MB of ${engine.budgetMb} MB budget ${ev("predicted")} <span class="muted">(weights only)</span>`;
  const disk = state.catalog.filter((m) => engine.cached.has(m.id) && !engine.res.has(m.id));
  $("ondisk").innerHTML = disk.map((m) => `<li>${esc(label(m))} <span class="muted">${Math.round(engine.sizes[m.id]?.mb || 0)} MB</span></li>`).join("") || '<li class="muted">Nothing yet.</li>';
  $("swaplog").innerHTML = engine.log.slice().reverse().slice(0, 14).map((e) => `<li><span class="act act-${e.action.split(" ")[0]}">${esc(e.action)}</span> ${esc(e.model)}${e.ms ? ` <span class="muted">${fmtMs(e.ms)}</span>` : ""}${e.detail ? `<br><span class="muted">${esc(e.detail)}</span>` : ""}</li>`).join("") || '<li class="muted">No swaps yet.</li>';
  renderSession();
  renderCatalog();
}

// Kit mode: the side panel shows the kit's memory, polled from /atlas/status.
function renderKitEngine() {
  const k = state.kitStatus;
  $("resident").innerHTML = (k.resident || []).map((r) => `<li class="${r.pinned ? "pinned" : ""}"><span class="grp">on your machine</span>
      <strong>${esc(r.name || r.key)}</strong><span class="small muted">${r.mem_gb != null ? r.mem_gb.toFixed(1) + " GB" : ""}${r.last_used_s_ago != null ? ` · used ${Math.round(r.last_used_s_ago)} s ago` : ""}</span></li>`).join("") || '<li class="muted">Only the router is loaded.</li>';
  const used = k.used_gb || 0, budget = k.usable_gb || k.budget_gb || 1;
  $("budget-bar").style.width = Math.min(100, (100 * used) / budget) + "%";
  $("budget-text").innerHTML = `${used.toFixed(1)} GB of ${budget.toFixed(1)} GB usable on the kit ${ev("measured")} <span class="muted">(policy ${esc(k.policy || "?")}, prefetch ${esc(k.prefetch || "?")})</span>`;
  $("ondisk").innerHTML = '<li class="muted">Managed by the kit (~/.cache/atlas-local/models).</li>';
  $("swaplog").innerHTML = '<li class="muted">Each answer lists its loads and unloads.</li>';
  renderSession();
}

function renderSession() {
  const s = session;
  const arts = s.artifacts();
  const lastPacket = [...s.turns].reverse().find((t) => t.packet_tokens != null);
  $("session-stats").innerHTML = `${s.turns.length} turns · ${arts.length} items (${arts.filter((a) => a.surrogate_text).length} with a text version)${lastPacket ? ` · last handoff ${lastPacket.packet_tokens} tokens ${ev("predicted")}` : ""}`;
  $("pinned").innerHTML = s.pinned.map((p, i) => `<span class="pin">${esc(p.text)}${p.by === "auto" ? ' <span class="muted small">auto</span>' : ""} <button type="button" class="x" data-unpin="${i}" aria-label="Remove ${esc(p.text)}">×</button></span>`).join("") || '<span class="muted small">No pinned facts. Names and styles you mention are pinned automatically.</span>';
}

function renderCatalog() {
  $("catalog").querySelector("tbody").innerHTML = state.catalog.filter((m) => !m.hidden).map((m) => {
    const s = engine.sizes[m.id];
    const size = s ? `${Math.round(s.mb)} MB ${ev(s.source)} <span class="muted small">${esc(s.dtype)}</span>` : "…";
    const status = engine.res.has(m.id) ? (engine.res.get(m.id).pinned ? "in memory (router)" : "in memory")
      : engine.loading.has(m.id) ? "loading…"
      : m.requires_webgpu && !state.hasWebGPU ? `<span class="muted small" title="${esc(m.note || "")}">needs WebGPU</span>`
      : `${engine.cached.has(m.id) ? '<span class="small">on disk</span> ' : ""}<button type="button" data-load="${esc(m.id)}">Load</button>`;
    return `<tr><td>${esc(state.routesInfo[m.route] || m.route)}</td>
      <td><a href="https://huggingface.co/${esc(m.id)}" target="_blank" rel="noopener">${esc(label(m))}</a></td>
      <td>${m.params_b ? (m.params_b >= 0.1 ? m.params_b.toFixed(2) + "B" : Math.round(m.params_b * 1000) + "M") : "?"}</td>
      <td>${m.atlas?.license_tier ? lic(m.atlas.license_tier) : esc(m.license || "")}</td><td>${size}</td><td>${status}</td></tr>`;
  }).join("");
}

function renderChoices() {
  const routes = Object.keys(state.routesInfo);
  $("choices").querySelector("tbody").innerHTML = routes.map((r) => {
    const cands = state.catalog.filter((m) => m.route === r || (m.also_routes || []).includes(r)).sort((a, b) => a.rank - b.rank);
    const kitOnly = state.kitOnly[r];
    const cur = state.choice[r] || "";
    const sel = cands.length ? `<select data-choice="${esc(r)}" aria-label="Model for ${esc(state.routesInfo[r])}">
        <option value="">Automatic (best that fits)</option>
        ${cands.map((m) => `<option value="${esc(m.id)}" ${cur === m.id ? "selected" : ""} ${m.requires_webgpu && !state.hasWebGPU ? "disabled" : ""}>${esc(label(m))} · ${Math.round(engine.sizes[m.id]?.mb || estimateMb(m, state.hasWebGPU))} MB${m.atlas?.license_tier && LIC ? " · " + LIC.TIERS[m.atlas.license_tier].short : ""}${m.requires_webgpu && !state.hasWebGPU ? " (needs WebGPU)" : ""}</option>`).join("")}
      </select>` : `<span class="muted small">${esc(kitOnly?.why || "No browser model")}</span>`;
    const m = state.catalog.find((x) => x.id === cur) || cands[0];
    const a = m?.atlas;
    const score = a?.norm_score != null ? `${a.norm_score}% ${ev((a.evidence || "published").toLowerCase())}` : a?.in_atlas ? '<span class="muted small">in atlas, not scored</span>' : '<span class="muted small">not in atlas</span>';
    const best = (a?.best_edge) || (kitOnly?.candidates?.[0] && { model_id: kitOnly.candidates[0].atlas_model_id, norm_score: kitOnly.candidates[0].norm_score, evidence: kitOnly.candidates[0].evidence, min_mem_gb: kitOnly.candidates[0].min_mem_gb });
    const bestTxt = best ? `${esc(best.model_id.split("/").pop())}${best.quant && !/^(none|bf16|f32|fp16)$/i.test(best.quant) ? ` (${esc(best.quant)})` : ""} <span class="muted small">${best.norm_score}%, ${best.min_mem_gb ? best.min_mem_gb.toFixed(1) + " GB" : ""}</span>` : "";
    return `<tr><td>${esc(state.routesInfo[r])}</td><td>${sel}</td><td>${cands.length ? score : ""}</td><td>${bestTxt}</td></tr>`;
  }).join("");
  $("add-route").innerHTML = routes.filter((r) => !state.kitOnly[r]).map((r) => `<option value="${esc(r)}">${esc(state.routesInfo[r])}</option>`).join("");
  // Composer: force one model for this message.
  const sel = $("route-mode");
  const keep = sel.value;
  sel.innerHTML = '<option value="auto">Picked for you</option>' + state.catalog.filter((m) => !m.hidden).map((m) => `<option value="${esc(m.id)}" ${m.requires_webgpu && !state.hasWebGPU ? "disabled" : ""}>${esc(label(m))}</option>`).join("");
  if ([...sel.options].some((o) => o.value === keep)) sel.value = keep;
}

// ---------- progress ----------
let progress = { key: null, files: {} };
function engineProgress(m, msg) {
  if (progress.key !== m.id) progress = { key: m.id, label: m.label, files: {} };
  progress.files[msg.file] = [msg.fileLoaded, msg.fileTotal];
  const [l, t] = Object.values(progress.files).reduce(([a, b], [x, y]) => [a + x, b + y], [0, 0]);
  $("progress").hidden = false;
  $("progress-bar").style.width = (t ? (100 * l) / t : 0) + "%";
  $("progress-text").textContent = `Downloading ${progress.label}: ${fmtMb(l)} of ${fmtMb(t)} (cached after the first time)`;
  if (t && l >= t) setTimeout(() => { if (progress.key === m.id) $("progress").hidden = true; }, 600);
}

// ---------- router ----------
async function loadRouter() {
  const m = state.routerModel;
  try {
    await engine.ensure(m, { estimate: estimateMb, pinned: true, reason: "the router is loaded at page open" });
    const out = {};
    for (const r of Object.keys(EXAMPLES)) out[r] = (await engine.run(m, "feature-extraction", { sentences: EXAMPLES[r], raw: true })).out.vectors;
    state.exampleEmb = out; state.routerReady = true;
    $("router-status").textContent = `${m.label} (${Math.round(engine.sizes[m.id]?.mb || 23)} MB) is loaded and stays loaded.`;
  } catch (e) {
    $("router-status").textContent = `Router model failed to load (${e.message}); using keyword rules only.`;
  }
  $("progress").hidden = true;
  renderEngine();
}
async function embed(text) { return (await engine.run(state.routerModel, "feature-extraction", { sentences: [text], raw: true })).out.vectors[0]; }

// ---------- conversation ----------
function addEl(html, cls) {
  const empty = $("thread").querySelector(".empty"); if (empty) empty.remove();
  const div = document.createElement("div"); div.className = cls; div.innerHTML = html;
  $("thread").appendChild(div); div.scrollIntoView({ block: "nearest" });
  return div;
}

function renderUser(text, attach) {
  const media = attach ? (attach.kind === "image" ? `<img src="${URL.createObjectURL(attach.blob)}" alt="Attached image" class="thumb">` : `<audio controls src="${URL.createObjectURL(attach.blob)}"></audio>`) : "";
  addEl(`<div class="who">You</div>${text ? `<p>${esc(text)}</p>` : ""}${media}`, "msg user");
}

function renderPlan(steps) {
  if (steps.length < 2) return null;
  return addEl(`<div class="who">Plan</div><ol class="plan">${steps.map((s) => `<li data-step="${s.id}"><span class="route">${esc(state.routesInfo[s.route] || s.route)}</span> <span class="muted small">${esc(s.why)}</span> <span class="st muted small"></span></li>`).join("")}</ol>`, "msg plan-card");
}

function stepCard(step, i, n) {
  const el = addEl(`<div class="who">${n > 1 ? `Step ${i + 1} of ${n} · ` : ""}<span class="route">${esc(state.routesInfo[step.route] || step.route)}</span> <span class="model"></span></div>
    <div class="swap small"></div><details class="think" hidden><summary>Model's thinking</summary><pre></pre></details>
    <div class="out"></div><div class="stats small"></div>
    <details class="why small"><summary>Why this model</summary><p class="why-text"></p></details>
    <details class="saw small" hidden><summary>What the model saw</summary><div class="saw-body"></div></details>`, "msg bot");
  const q = (s) => el.querySelector(s);
  return { el, q };
}

function stepStatus(planEl, id, text) { if (planEl) { const li = planEl.querySelector(`[data-step="${id}"] .st`); if (li) li.textContent = text; } }

function showText(card, s, final) {
  const m = s.match(/^\s*<think>([\s\S]*?)(<\/think>|$)([\s\S]*)$/);
  if (m) {
    const th = card.q(".think"); th.hidden = false; th.querySelector("pre").textContent = m[1].trim();
    if (!final && !m[2]) th.open = true;
    card.q(".out").textContent = m[3].trim();
    return m[3].trim();
  }
  const t = s.replace(/<\/?think>/g, "");
  card.q(".out").textContent = t;
  return t;
}

async function send() {
  if (state.busy) return;
  const text = $("prompt").value.trim();
  const attach = state.attach;
  if (!text && !attach) return;
  state.busy = true; $("run").disabled = true; $("stop").disabled = false;
  $("prompt").value = ""; clearAttachment();
  renderUser(text, attach);
  try {
    if (state.backend === "kit") await sendKit(text, attach);
    else await sendBrowser(text, attach);
  } catch (err) {
    addEl(`<p class="error">Something went wrong: ${esc(err.message)}</p>`, "msg bot");
  } finally {
    state.busy = false; $("run").disabled = false; $("stop").disabled = true; $("progress").hidden = true;
    renderEngine(); renderDevice();
  }
}

async function sendBrowser(text, attach) {
  const mode = $("route-mode").value;
  const forced = mode !== "auto" ? state.catalog.find((m) => m.id === mode) : null;
  const steps = await plan(text, {
    attached: attach?.kind || null, session,
    embed: state.routing === "auto" && state.routerReady ? embed : null, examplesEmb: state.exampleEmb,
    manualRoute: forced?.route || null,
  });
  const userTurn = session.addUser(text, attach ? [attach] : [], steps.map(({ id, route, depends_on }) => ({ id, route, model: null, depends_on, status: "pending" })));
  const userArtifact = userTurn.artifacts[0] || null;
  const planEl = renderPlan(steps);
  let prev = userArtifact ? { kind: userArtifact.kind, artifact: userArtifact, blob: attach.blob } : null;
  for (let i = 0; i < steps.length; i++) {
    const step = steps[i];
    const pstep = userTurn.plan[i];
    const card = stepCard(step, i, steps.length);
    card.q(".why-text").textContent = `Task: ${step.why}.`;
    stepStatus(planEl, step.id, "working…");
    if (state.kitOnly[step.route]) {
      kitOnlyNotice(card, step);
      pstep.status = "needs local kit"; stepStatus(planEl, step.id, "needs the local kit");
      continue;
    }
    const pm = forced ? { model: forced, why: "chosen by you for this message" } : pickModel(step.route, state.catalog, { budgetMb: engine.budgetMb, loaded: engine.res, sizes: engine.sizes, hasWebGPU: state.hasWebGPU, choice: state.choice });
    card.q(".why-text").textContent += ` Model: ${pm.why}.`;
    if (!pm.model) { card.q(".out").innerHTML = `<p class="error">${esc(pm.why)}</p>`; pstep.status = "skipped"; stepStatus(planEl, step.id, "skipped"); continue; }
    const m = pm.model; pstep.model = m.id;
    card.q(".model").innerHTML = `· ${esc(label(m))}`;
    // Plan lookahead: start downloading the next step's model while this one runs.
    const next = steps[i + 1];
    if (next && !state.kitOnly[next.route] && $("prefetch").checked) {
      const nm = pickModel(next.route, state.catalog, { budgetMb: engine.budgetMb, loaded: engine.res, sizes: engine.sizes, hasWebGPU: state.hasWebGPU, choice: state.choice }).model;
      if (nm && nm.id !== m.id && (engine.sizes[nm.id]?.mb ?? 1e9) <= PREFETCH_CAP_MB) engine.prefetch(nm, `next step in the plan (${next.route})`).then(renderEngine);
    }
    const t0 = performance.now();
    let got;
    try {
      got = await engine.ensure(m, { estimate: estimateMb, reason: `step ${i + 1}: ${step.route}` });
    } catch (err) {
      card.q(".out").innerHTML = `<p class="error">Could not load ${esc(m.label)}: ${esc(err.message)}</p>`;
      pstep.status = "failed"; stepStatus(planEl, step.id, "failed"); continue;
    }
    renderEngine();
    const swapMs = performance.now() - t0;
    card.q(".swap").innerHTML = got.hit ? `${ev("measured")} already in memory, no swap`
      : `${ev("measured")} swapped in: ${got.fromCache ? "loaded from the browser cache" : "downloaded and loaded"} in ${fmtMs(swapMs)}${got.evicted.length ? `; unloaded ${esc(got.evicted.join(", "))}` : ""}${got.entry.fallback ? `; ${esc(got.entry.fallback)}` : ""}`;
    try {
      const out = await execute(m, step, prev, card, i === 0 ? attach : null);
      const res = out.res;
      const stats = [];
      if (!got.hit) stats.push(`swap ${fmtMs(swapMs)}`);
      if (res.firstTokenMs != null) stats.push(`first token ${fmtMs(res.firstTokenMs)}`);
      if (res.tokPerSec) stats.push(`${res.tokPerSec.toFixed(1)} tokens/s (${res.nTokens} tokens)`);
      stats.push(`run ${fmtMs(res.totalMs)}`);
      card.q(".stats").innerHTML = `${ev("measured")} on this device, ${got.entry.device === "webgpu" ? "WebGPU" : "WebAssembly"} · ${esc(got.entry.dtype)}: ${stats.join(" · ")}`;
      state.lastMeasurement = {
        schema: "atlas-browser-measurement/0.2", evidence: "MEASURED (community, browser)",
        model: m.id, task: m.task, route: step.route, backend: got.entry.device, dtype: got.entry.dtype,
        runtime: `transformers.js ${engine.libVersion}`, load_ms: got.hit ? null : Math.round(got.entry.loadMs), swap_ms: got.hit ? 0 : Math.round(swapMs),
        from_cache: !!got.fromCache, first_token_ms: res.firstTokenMs && Math.round(res.firstTokenMs), tok_per_s: res.tokPerSec && +res.tokPerSec.toFixed(2),
        new_tokens: res.nTokens, total_ms: Math.round(res.totalMs), cold_load: !got.hit, plan_steps: steps.length,
        device: { gpu: state.gpuInfo, threads: navigator.hardwareConcurrency, wasm_threads: window.crossOriginIsolated, device_memory_gb: navigator.deviceMemory ?? null, ua: navigator.userAgentData?.platform || navigator.platform },
        date: new Date().toISOString().slice(0, 10),
      };
      shareRow(card);
      session.addAssistant({ step: step.id, route: step.route, model: m.id, text: out.text || "", artifacts: out.artifacts || [], packet: out.packet });
      prev = out.next;
      pstep.status = "done"; stepStatus(planEl, step.id, `done · ${m.label}`);
    } catch (err) {
      card.q(".out").innerHTML = `<p class="error">${esc(err.message)}</p>`;
      pstep.status = "failed"; stepStatus(planEl, step.id, "failed");
      if (/Aborted|out of memory|memory access out of bounds|RangeError/i.test(err.message)) { engine.unload(m.id, "ran out of WebAssembly memory"); }
    }
    renderEngine();
  }
  anticipate();
}

function kitOnlyNotice(card, step) {
  const k = state.kitOnly[step.route];
  const c = (k.candidates || []).map((x) => `<li>${esc(x.atlas_model_id)} <span class="muted small">${esc(x.sub_area)} · ${x.norm_score ?? "?"}% of the best open model ${ev((x.evidence || "published").toLowerCase())} · needs about ${x.min_mem_gb ? x.min_mem_gb.toFixed(1) : "?"} GB</span></li>`).join("");
  card.q(".model").textContent = "· not available in a browser";
  card.q(".out").innerHTML = `<p>${esc(k.why)} The session so far (including any images) carries over if you switch <em>Run on</em> to the local kit in Models and settings.</p>${c ? `<p class="small">Best edge options in the atlas:</p><ul class="small">${c}</ul>` : ""}`;
}

// Resolve the step's input from the attachment, the previous step, or the session.
function pickInput(kind, step, prev, attach) {
  if (attach?.kind === kind) return { blob: attach.blob, artifact: session.latest(kind) };
  if (prev?.kind === kind) return { blob: prev.blob, artifact: prev.artifact };
  const a = session.latest(kind);
  return a ? { blob: session.blobs.get(a.id), artifact: a } : null;
}
const afterColon = (s) => { const m = String(s).match(/:\s*([\s\S]{3,})$/); return m ? m[1].trim() : null; };

async function execute(m, step, prev, card, attach) {
  const out = card.q(".out");
  const prevText = prev?.kind === "text" ? prev.text : null;
  if (m.task === "text-generation") {
    const packet = session.buildPacket({ route: step.route, instruction: step.text || prevText || "Continue.", ctxTokens: m.ctx_tokens || 2048, reserveOut: m.max_new_tokens ?? 384, k: +$("k-turns").value });
    showPacket(card, packet);
    let buf = "";
    const res = await engine.run(m, m.task, { messages: packet.messages }, { max_new_tokens: m.max_new_tokens ?? 384 }, (t) => { buf += t; showText(card, buf); });
    const text = showText(card, res.out || buf, true);
    return { res, text, packet, next: { kind: "text", text } };
  }
  if (m.task === "summarization") {
    const body = afterColon(step.text) || prevText || session.lastAssistantText();
    if (!body) throw new Error("nothing to summarize yet: paste the text after a colon");
    let buf = "";
    const res = await engine.run(m, m.task, { text: body }, { max_new_tokens: 160 }, (t) => { buf += t; out.textContent = buf; });
    out.textContent = res.out;
    return { res, text: res.out, next: { kind: "text", text: res.out } };
  }
  if (m.task === "feature-extraction") {
    const sentences = step.text.split("\n").map((s) => s.trim()).filter(Boolean).filter((s, i) => !(i === 0 && /compare|similar/i.test(s) && s.endsWith(":")));
    if (sentences.length < 2) throw new Error("put at least two sentences on separate lines");
    const res = await engine.run(m, m.task, { sentences });
    const { sims } = res.out;
    out.innerHTML = `<div class="table-wrap"><table class="sims"><tr><th></th>${sentences.map((_, i) => `<th>${i + 1}</th>`).join("")}</tr>${sentences.map((s, i) =>
      `<tr><th title="${esc(s)}">${i + 1}. ${esc(s.slice(0, 50))}</th>${sims[i].map((v) => `<td style="--v:${Math.max(0, v)}">${v.toFixed(2)}</td>`).join("")}</tr>`).join("")}</table></div>
      <p class="muted small">Cosine similarity of sentence embeddings (1 = same meaning). Computed by the router model itself, so nothing was loaded.</p>`;
    const text = `Similarity of ${sentences.length} sentences computed.`;
    return { res, text, next: { kind: "text", text } };
  }
  if (m.task === "automatic-speech-recognition") {
    const inp = pickInput("audio", step, prev, attach);
    if (!inp) throw new Error("attach or record audio first");
    const res = await engine.run(m, m.task, { audio: await decodeAudio(inp.blob) });
    out.textContent = res.out;
    if (inp.artifact) session.setSurrogate(inp.artifact.id, `Transcript: ${res.out}`);
    return { res, text: res.out, next: { kind: "text", text: res.out } };
  }
  if (m.task === "image-classification") {
    const inp = pickInput("image", step, prev, attach);
    if (!inp) throw new Error("attach an image first");
    const res = await engine.run(m, m.task, { image: inp.blob });
    out.innerHTML = res.out.map((p) => `<div class="bar"><span>${esc(p.label)}</span><div style="width:${(100 * p.score).toFixed(1)}%"></div><em>${(100 * p.score).toFixed(1)}%</em></div>`).join("");
    const text = "Top labels: " + res.out.slice(0, 3).map((p) => `${p.label} (${(100 * p.score).toFixed(0)}%)`).join(", ");
    if (inp.artifact && !inp.artifact.surrogate_text) session.setSurrogate(inp.artifact.id, text);
    return { res, text, next: { kind: "text", text } };
  }
  if (m.task === "image-text-to-text") {
    const inp = pickInput("image", step, prev, attach);
    if (!inp) throw new Error("attach an image first");
    const ask = step.bridge || !/\?|\b(what|how|which|who|where|read|describe)\b/i.test(step.text || "") ? "Describe this image in two or three sentences." : step.text;
    let buf = "";
    const res = await engine.run(m, m.task, { image: inp.blob, question: ask }, { max_new_tokens: m.max_new_tokens ?? 200 }, (t) => { buf += t; out.textContent = buf; });
    out.textContent = res.out;
    if (inp.artifact) session.setSurrogate(inp.artifact.id, `Image: ${res.out}`);
    return { res, text: res.out, next: { kind: "text", text: res.out } };
  }
  if (m.task === "text-to-speech") {
    const own = afterColon(step.text) || (String(step.text).match(/["“]([^"”]{3,})["”]/) || [])[1];
    const say = String(own || prevText || session.lastAssistantText() || "").replace(/<think>[\s\S]*?<\/think>/g, "").replace(/[*#`_>]/g, "").trim().slice(0, m.max_chars || 600);
    if (!say) throw new Error("nothing to read aloud yet");
    const res = await engine.run(m, m.task, { text: say });
    const url = URL.createObjectURL(res.out.audio);
    out.innerHTML = `<audio controls src="${url}"></audio><p class="muted small">${res.out.seconds.toFixed(1)} s of speech for: “${esc(say.slice(0, 160))}${say.length > 160 ? "…" : ""}”</p>`;
    const art = session.addArtifact("audio", res.out.audio, { surrogate_text: `Spoken audio of: ${say}`, produced_by: { model: m.id, step: step.id }, spec: say });
    return { res, text: "", artifacts: [art], next: { kind: "audio", blob: res.out.audio, artifact: art } };
  }
  if (m.task === "text-to-image") {
    const facts = session.pinned.map((p) => p.text).filter((f) => /style|name:/.test(f)).join(", ");
    const own = refersToText(step.text) ? step.text.replace(/^(please\s+)?(draw|paint|sketch|illustrate|(make|create|generate|design|render|produce)( me)?( an?| the)? (image|picture|photo|illustration|drawing|poster|logo)( of)?)\s*/i, "") : null;
    const prompt = String(own || prevText || session.lastAssistantText() || step.text).replace(/<think>[\s\S]*?<\/think>/g, "").trim().slice(0, 400) + (facts ? `. ${facts}` : "");
    out.innerHTML = `<p class="muted small">Generating from: “${esc(prompt.slice(0, 200))}”…</p>`;
    const res = await engine.run(m, m.task, { prompt });
    const url = URL.createObjectURL(res.out.image);
    out.innerHTML = `<img src="${url}" alt="${esc("Generated: " + prompt.slice(0, 120))}" class="gen"><p class="muted small">Prompt: “${esc(prompt.slice(0, 240))}”</p>`;
    const art = session.addArtifact("image", res.out.image, { surrogate_text: `Image generated from the prompt: ${prompt}`, produced_by: { model: m.id, step: step.id }, spec: prompt });
    return { res, text: "", artifacts: [art], next: { kind: "image", blob: res.out.image, artifact: art } };
  }
  throw new Error("unsupported task " + m.task);
}

function showPacket(card, p) {
  const d = card.q(".saw"); d.hidden = false;
  d.querySelector("summary").textContent = `What the model saw (${p.total} of ${p.budget} tokens)`;
  d.querySelector(".saw-body").innerHTML = `<table class="packet"><tr><th>Part</th><th>Tokens ${ev("predicted")}</th></tr>${p.parts.map((x) => `<tr><td>${esc(x.name)}</td><td>${x.tokens}</td></tr>`).join("")}</table>
    <pre>${esc(p.messages.map((mm) => `[${mm.role}] ${mm.content}`).join("\n\n"))}</pre>`;
}

function shareRow(card) {
  const row = document.createElement("div"); row.className = "row share small";
  const meas = state.lastMeasurement;
  row.innerHTML = `<button type="button" class="small">Copy measurement (JSON)</button>${CFG.issueUrl ? '<a target="_blank" rel="noopener">Share it with the atlas</a>' : ""}<span class="muted">Opt-in. Model, backend and timing only, never your prompt.</span>`;
  row.querySelector("button").onclick = () => navigator.clipboard.writeText(JSON.stringify(meas, null, 2));
  const a = row.querySelector("a");
  if (a) { const body = "Browser measurement from the live demo (opt-in, no prompt included):\n\n```json\n" + JSON.stringify(meas, null, 2) + "\n```"; a.href = `${CFG.issueUrl}?labels=browser-measurement&title=${encodeURIComponent("Browser measurement: " + meas.model)}&body=${encodeURIComponent(body)}`; }
  card.el.appendChild(row);
}

// After a turn: download (and maybe warm) the model the user is likely to need next.
async function anticipate() {
  if (!session.lastRoute || !$("prefetch").checked) return;
  for (const { route, p } of predictNext(session.lastRoute, session.transitions).slice(0, 2)) {
    if (state.kitOnly[route]) continue;
    const m = pickModel(route, state.catalog, { budgetMb: engine.budgetMb, loaded: engine.res, sizes: engine.sizes, hasWebGPU: state.hasWebGPU, choice: state.choice }).model;
    if (!m || engine.res.has(m.id)) continue;
    const why = `likely next: ${state.routesInfo[route] || route} (${Math.round(p * 100)}%)`;
    if ((engine.sizes[m.id]?.mb ?? 1e9) <= PREFETCH_CAP_MB) await engine.prefetch(m, why);
    if ($("warm").checked && engine.cached.has(m.id)) await engine.warm(m, estimateMb, why).catch(() => {});
    renderEngine();
    break;
  }
}

// ---------- local kit ----------
async function checkKit() {
  kit = new KitEngine($("kit-url").value);
  try {
    const s = await kit.status();
    state.kitStatus = s;
    const resident = (s.resident || []).map((r) => r.model || r.key || r).join(", ");
    $("kit-status").innerHTML = `${ev("measured")} Connected. Budget ${s.budget_gb ?? "?"} GB, in memory: ${esc(resident || "router only")}.`;
    return true;
  } catch (e) {
    $("kit-status").innerHTML = `<span class="error">No local kit at ${esc(kit.base)} (${esc(e.message)}).</span> Start it with <code>./kit/atlas-local up</code>.`;
    return false;
  }
}

// Sub-area id (engine) -> route label (this page).
function kitRouteName(sub) {
  const r = Object.entries(state.subToRoute).find(([, v]) => v === sub)?.[0];
  return state.routesInfo[r] || sub;
}

async function sendKit(text, attach) {
  const attachments = [];
  if (attach) attachments.push({ kind: attach.kind, name: attach.name, data_url: await new Promise((r) => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(attach.blob); }) });
  // The kit keeps its own session memory (same schema); the page mirrors it for display.
  session.addUser(text, attach ? [attach] : []);
  const live = addEl('<div class="who">Local kit</div><p class="swap small">Planning…</p>', "msg bot");
  const t0 = performance.now();
  const r = await kit.chat({
    sessionId: session.id, messages: [{ role: "user", content: text || "(see attachment)" }], attachments,
    onEvent: (e) => {
      const p = live.querySelector(".swap");
      if (e.event === "plan") p.textContent = "Plan: " + e.plan.map((s) => kitRouteName(s.route)).join(" → ");
      else if (e.event === "step_start") p.textContent += ` · ${kitRouteName(e.route)}: loading ${e.model || "a model"}…`;
      else if (e.event === "step_done") p.textContent += e.error ? " failed" : " done";
    },
  });
  live.remove();
  const a = r.atlas || {};
  const steps = a.steps?.length ? a.steps : [{ route: a.route, model: a.model, text: r.choices?.[0]?.message?.content || "" }];
  if (steps.length > 1) addEl(`<div class="who">Plan (local kit)</div><ol class="plan">${steps.map((s) => `<li><span class="route">${esc(kitRouteName(s.route))}</span> <span class="muted small">${esc(s.model || "no model")}${s.error ? " · failed" : ""}</span></li>`).join("")}</ol>`, "msg plan-card");
  steps.forEach((s, i) => {
    const card = stepCard({ route: "auto" }, i, steps.length);
    card.q(".who .route").textContent = kitRouteName(s.route);
    card.q(".why").hidden = true;
    card.q(".model").textContent = s.model ? `· ${s.model}` : "";
    card.q(".swap").innerHTML = s.model ? `${ev("measured")} on your machine: ${s.hits?.[0] ? "already in memory" : `loaded in ${fmtMs(1000 * (s.load_s || 0))}`}${s.evicted?.length ? `; unloaded ${esc(s.evicted.join(", "))}` : ""}${s.prefetched?.length ? `; prefetched ${esc(s.prefetched.join(", "))}` : ""}` : "";
    if (s.error) card.q(".out").innerHTML = `<p class="error">${esc(s.error)}</p>`;
    else showText(card, s.text || "", true);
    if (s.note) card.q(".out").insertAdjacentHTML("beforeend", `<p class="small muted">${esc(s.note)}</p>`);
    const art = s.artifact;
    if (art) {
      const url = kit.artifactUrl(a.session_id || session.id, art.id);
      card.q(".out").insertAdjacentHTML("beforeend", art.kind === "image" ? `<img class="gen" src="${esc(url)}" alt="${esc(art.surrogate_text || "image")}">` : art.kind === "audio" ? `<audio controls src="${esc(url)}"></audio>` : art.kind === "video" ? `<video controls src="${esc(url)}"></video>` : "");
    }
    card.q(".stats").innerHTML = `${ev("measured")} ${[s.run_s != null && `run ${fmtMs(1000 * s.run_s)}`, s.ttft_s != null && `first token ${fmtMs(1000 * s.ttft_s)}`].filter(Boolean).join(" · ")}`;
    if (s.packet_tokens) { const d = card.q(".saw"); d.hidden = false; d.querySelector("summary").textContent = "What the model saw (tokens per part)"; d.querySelector(".saw-body").innerHTML = `<table class="packet">${Object.entries(s.packet_tokens).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${v}</td></tr>`).join("")}</table>`; }
    session.addAssistant({ step: s.step || `p${i + 1}`, route: s.route, model: s.model || "local-kit", text: s.text || "", artifacts: art ? [{ ...art, ref: "kit" }] : [] });
  });
  const t = a.timings || {};
  addEl(`<p class="small muted">${ev("measured")} Local kit turn: ${[t.route_ms != null && `plan ${fmtMs(t.route_ms)}`, t.swap_ms != null && `swaps ${fmtMs(t.swap_ms)}`, `total ${fmtMs(t.total_ms ?? performance.now() - t0)}`, a.peak_rss_gb && `peak memory ${a.peak_rss_gb} GB`].filter(Boolean).join(" · ")}. In memory now: ${esc((a.resident || []).map((x) => x.model || x.key || x).join(", ") || "router only")}.</p>`, "msg note");
}

// ---------- attachments ----------
function clearAttachment() { state.attach = null; $("audio").value = ""; $("image").value = ""; $("attach").textContent = ""; }
function setAttachment(kind, blob, name) { state.attach = blob ? { kind, blob, name } : null; $("attach").textContent = blob ? `${kind === "image" ? "Image" : "Audio"}: ${name}` : ""; if (kind === "image") $("audio").value = ""; else $("image").value = ""; }
let rec;
async function toggleRecord() {
  if (rec?.state === "recording") { rec.stop(); return; }
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const chunks = [];
  rec = new MediaRecorder(stream);
  rec.ondataavailable = (e) => chunks.push(e.data);
  rec.onstop = () => { stream.getTracks().forEach((t) => t.stop()); setAttachment("audio", new Blob(chunks, { type: rec.mimeType }), "recording"); $("record").textContent = "Record"; };
  rec.start(); $("record").textContent = "Stop recording";
}
async function decodeAudio(blob) {
  const ctx = new AudioContext({ sampleRate: 16000 });
  const buf = await ctx.decodeAudioData(await blob.arrayBuffer());
  const ch = buf.numberOfChannels > 1 ? buf.getChannelData(0).map((x, i) => (x + buf.getChannelData(1)[i]) / 2) : buf.getChannelData(0);
  ctx.close();
  return ch;
}

// ---------- custom models ----------
const TASK_FOR = { chat: "text-generation", reasoning: "text-generation", code: "text-generation", summarize: "summarization", similarity: "feature-extraction", transcribe: "automatic-speech-recognition", speak: "text-to-speech", "describe-image": "image-text-to-text", "classify-image": "image-classification", "make-image": "text-to-image" };
const GROUP_FOR = { chat: "text", reasoning: "text", code: "text", summarize: "text", similarity: "text", transcribe: "speech", speak: "speech", "describe-image": "vision", "classify-image": "vision", "make-image": "generation" };
function customModels() { try { return JSON.parse(localStorage.getItem("atlas-demo-custom") || "[]"); } catch { return []; } }
function addCustom(e) {
  e.preventDefault();
  const id = $("add-id").value.trim(); const route = $("add-route").value; const dt = $("add-dtype").value;
  if (!/^[\w.-]+\/[\w.-]+$/.test(id)) { $("add-status").textContent = "Use the form owner/name."; return; }
  const m = { id, label: id.split("/")[1], route, group: GROUP_FOR[route], task: TASK_FOR[route], params_b: null, license: "see model card", dtype: { webgpu: dt === "q4" ? "q4f16" : dt, wasm: dt }, rank: 9, custom: true, ctx_tokens: 2048 };
  const list = customModels().filter((x) => x.id !== id); list.push(m);
  localStorage.setItem("atlas-demo-custom", JSON.stringify(list));
  state.catalog = state.catalog.filter((x) => x.id !== id); state.catalog.push(m);
  state.choice[route] = id; localStorage.setItem("atlas-demo-choice", JSON.stringify(state.choice));
  engine.fetchSize(m, estimateMb).then(() => { renderChoices(); renderEngine(); });
  $("add-status").textContent = `Added. ${m.label} is now the model for “${state.routesInfo[route]}”.`;
  renderChoices(); renderEngine();
}

// ---------- init ----------
async function init() {
  const data = await (await fetch("../data/demo_models.json")).json();
  state.catalog = [...data.models, ...customModels()]; state.runtime = data.runtime; state.routesInfo = data.routes; state.groups = data.groups || {}; state.kitOnly = data.kit_only || {}; state.subToRoute = data.route_sub_area || {};
  state.routerModel = state.catalog.find((m) => m.role === "router");
  const budget = await detectDevice();
  engine = new BrowserEngine({ cdn: data.runtime.cdn, onEvent: () => renderEngine(), onProgress: engineProgress });
  engine.hasWebGPU = state.hasWebGPU; engine.budgetMb = budget;
  window.__demo = { state, engine, session, get loaded() { return engine.res; }, get sizes() { return engine.sizes; }, get catalog() { return state.catalog; }, get libVersion() { return engine.libVersion; }, get hasWebGPU() { return state.hasWebGPU; }, get routesInfo() { return state.routesInfo; }, get lastMeasurement() { return state.lastMeasurement; }, set lastMeasurement(v) { state.lastMeasurement = v; }, get routerReady() { return state.routerReady; } };

  $("budget").value = budget;
  const setBudget = () => {
    engine.budgetMb = +$("budget").value;
    $("budget-val").textContent = `${engine.budgetMb} MB`;
    $("budget-note").textContent = "Models are unloaded when a new one would go over this. " + (navigator.deviceMemory ? `Default is a quarter of the ${navigator.deviceMemory} GB your browser reports.` : "Your browser does not report memory, so the default assumes 4 GB.");
    renderEngine();
  };
  $("budget").oninput = setBudget; $("budget").onchange = () => engine.enforceBudget(); setBudget();
  renderDevice(); renderChoices(); renderEngine();

  // Sizes first for the router so it can load right away; the rest in parallel.
  await engine.fetchSize(state.routerModel, estimateMb);
  // Served by the local kit (or #backend=kit): the router runs in the kit, not in this tab.
  const kitMode = new URLSearchParams(location.hash.slice(1)).get("backend") === "kit";
  const routerP = kitMode ? Promise.resolve($("router-status").textContent = "The router runs in the local kit on this computer.") : loadRouter();
  await Promise.all(state.catalog.filter((m) => m !== state.routerModel).map((m) => engine.fetchSize(m, estimateMb)));
  renderChoices(); renderEngine();

  const chip = (s, i) => `<button type="button" class="chip" data-scn="${i}">${esc(s.label)}</button>`;
  const chips = (chain) => SCENARIOS.map((s, i) => (!!s.chain === chain ? chip(s, i) : "")).join("");
  $("examples").innerHTML = `<div>Try: ${chips(false)}</div><div>Several steps: ${chips(true)}</div>`;
  document.addEventListener("click", async (e) => {
    const t = e.target.closest("button"); if (!t) return;
    if (t.dataset.scn) { const s = SCENARIOS[+t.dataset.scn]; $("prompt").value = s.prompt; if (s.needs === "image" && state.attach?.kind !== "image") $("attach").textContent = "Attach a photo for this one."; $("prompt").focus(); }
    if (t.dataset.unload) { engine.unload(t.dataset.unload); renderEngine(); renderDevice(); }
    if (t.dataset.unpin) { session.unpin(+t.dataset.unpin); renderSession(); }
    if (t.dataset.load) {
      t.disabled = true;
      try { await engine.ensure(state.catalog.find((m) => m.id === t.dataset.load), { estimate: estimateMb, reason: "loaded by you" }); }
      catch (err) { addEl(`<p class="error">${esc(err.message)}</p>`, "msg bot"); }
      $("progress").hidden = true; renderEngine(); renderDevice();
    }
  });
  document.addEventListener("change", (e) => {
    const r = e.target.dataset?.choice; if (!r) return;
    if (e.target.value) state.choice[r] = e.target.value; else delete state.choice[r];
    localStorage.setItem("atlas-demo-choice", JSON.stringify(state.choice)); renderChoices();
  });
  $("run").onclick = send;
  $("prompt").addEventListener("keydown", (e) => { if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) send(); });
  $("stop").onclick = () => engine.stop();
  $("record").onclick = () => toggleRecord().catch((err) => addEl(`<p class="error">${esc(err.message)}</p>`, "msg bot"));
  $("audio").onchange = (e) => setAttachment("audio", e.target.files[0] || null, e.target.files[0]?.name);
  $("image").onchange = (e) => setAttachment("image", e.target.files[0] || null, e.target.files[0]?.name);
  $("clear-cache").onclick = async () => { await engine.clearCache(); renderEngine(); renderDevice(); };
  $("policy").onchange = (e) => { engine.policy = e.target.value; };
  $("routing").onchange = (e) => { state.routing = e.target.value; };
  $("pin-form").onsubmit = (e) => { e.preventDefault(); session.pin($("pin-input").value, "user"); $("pin-input").value = ""; renderSession(); };
  $("export-session").onclick = () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(session.toJSON(), null, 2)], { type: "application/json" })); a.download = `${session.id}.json`; a.click(); };
  $("new-session").onclick = () => { session.reset(); $("thread").innerHTML = '<p class="muted empty">New session. Models already in memory stay loaded.</p>'; renderSession(); };
  $("add-model").onsubmit = addCustom;
  $("kit-check").onclick = checkKit;
  document.querySelectorAll('input[name="backend"]').forEach((r) => r.addEventListener("change", async (e) => {
    state.backend = e.target.value;
    if (state.backend === "kit" && !(await checkKit())) { state.backend = "browser"; document.querySelector('input[name="backend"][value="browser"]').checked = true; }
    $("backend-label").textContent = state.backend === "kit" ? `Running on the local kit (${kit.base})` : "Running in this browser";
    if (state.backend !== "kit") state.kitStatus = null;
    renderEngine();
  }));
  // Kit instructions: the repository link comes from config.js only (anonymous builds hide it).
  if (CFG.repoUrl) {
    $("kit-cmd").innerHTML = `<code>git clone ${esc(CFG.repoUrl)}.git\ncd ${esc(CFG.repoUrl.split("/").pop())}\n./kit/atlas-local up</code>`;
    $("kit-more").insertAdjacentHTML("beforeend", ` <a href="${esc(CFG.repoUrl)}/tree/main/kit">Kit instructions</a>.`);
    $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(CFG.repoUrl)}">Source code</a>.`);
  }
  const hashArgs = new URLSearchParams(location.hash.slice(1));
  // Served by the local kit (or #backend=kit): drive the kit from the start.
  if (hashArgs.get("backend") === "kit") {
    if (location.hostname === "127.0.0.1" || location.hostname === "localhost") $("kit-url").value = location.origin;
    const r = document.querySelector('input[name="backend"][value="kit"]'); r.checked = true; r.dispatchEvent(new Event("change"));
  }
  const want = hashArgs.get("model");
  const pre = want && state.catalog.find((m) => m.atlas_model_id === want || m.id === want);
  if (pre) { $("route-mode").value = pre.id; $("prompt").value = EXAMPLES[pre.route]?.[0] || ""; }
  setInterval(renderDevice, 5000);
  setInterval(async () => { if (state.backend === "kit" && kit) { try { state.kitStatus = await kit.status(); renderEngine(); } catch { /* kit stopped */ } } }, 3000);
  await routerP;
}

init();
