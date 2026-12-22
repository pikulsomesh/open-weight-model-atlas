// One model in detail: model.html?id=<owner>/<name>[&hw=<device>][&task=<task>].
// Data: modeldata.js (records and cells of this model), data/links/<shard>.json (family, written by
// tools/build_model_links.py), data/licenses.json (through license.js). Everything shown is already in
// the snapshot; this page only words it and applies the file rule from guide.html#quant.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const LIC = window.ATLAS_LIC, FAM = window.ATLAS_FAMILY, DEV = window.ATLAS_DEVICE, DATA = window.ATLAS_MODELS, LAB = window.ATLAS_LABELS;
  const EV_HELP = {
    MEASURED: "Run by this project with the bench harness",
    PUBLISHED: "From a paper, model card, leaderboard or the model host",
    PREDICTED: "Computed by this project from other quantities",
  };
  const ev = (l) => (l ? `<span class="ev ${esc(l.toLowerCase())}" title="${esc(EV_HELP[l])}">${esc(l)}</span>` : "");
  const UNIT = { gen_tok_s: "tokens per second", rtfx: "× real time", rtf: "of the clip's length to process it", s_per_image: "seconds per image",
    s_per_video: "seconds per video", texts_s: "texts per second", images_s: "images per second", pairs_s: "pairs per second" };
  const CONTEXT_METRICS = { livecodebench: "LiveCodeBench", docvqa_anls: "DocVQA (ANLS)", ifeval: "IFEval accuracy" };

  const num = (v) => (v == null ? "" : v === 0 ? "0" : v >= 100 ? String(Math.round(v)) : v >= 10 ? v.toFixed(1) : v >= 1 ? v.toFixed(2) : String(+v.toPrecision(2)));
  const gb = (v) => (v == null ? "?" : v >= 0.1 ? `${v >= 10 ? Math.round(v) : v.toFixed(1)} GB` : `${Math.max(1, Math.round(v * 1000))} MB`);
  const size = (n) => (!n ? "size unknown" : n >= 1e9 ? `${+(n / 1e9).toFixed(n >= 1e10 ? 0 : 1)}B` : n >= 1e6 ? `${Math.round(n / 1e6)}M` : `${Math.round(n / 1e3)}K`);
  const day = (d) => { const x = /^(\d{4})-(\d\d)(?:-(\d\d))?/.exec(d || ""); return x ? `${["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][+x[2] - 1]} ${x[1]}` : ""; };
  const shortName = (id) => id.split("/").pop();
  const hf = (id) => `https://huggingface.co/${id}`;
  const pageUrl = (id, hw) => `model.html?id=${encodeURIComponent(id).replace(/%2F/g, "/")}${hw ? "&hw=" + encodeURIComponent(hw) : ""}`;
  const ext = (u, t) => `<a href="${esc(u)}" target="_blank" rel="noopener">${t}</a>`;
  const bits = (r) => r.bits_per_weight || r.quant_bits || 16;
  // The bits in a GGUF file's name (Q4_K_M -> 4). In small models some layers stay at higher precision, so
  // the average bits per number can be well above the name's; the guide's rule goes by the name.
  const nominal = (r) => { const x = /Q(\d)/i.exec(r.quant_type || ""); return x ? +x[1] : bits(r); };
  const isOriginal = (r) => r.quant_method === "none";
  const speedText = (s) => (s ? `${s.low != null ? s.value : num(s.value)}${s.evidence_level === "MEASURED" && s.std != null ? ` ± ${num(s.std)}` : s.low != null ? ` (${s.low} to ${s.high})` : ""} ${esc(UNIT[s.metric] || s.metric)} ${ev(s.evidence_level)}` : "");
  const fits = (f) => f === "fits" || f === "tight";

  const st = { id: null, m: null, orig: null, meta: null, index: null, hw: null, task: null };

  // Back to the list with the same task, device and license choice.
  const homeUrl = () => `index.html#task=${st.task}&hw=${st.hw}${st.lic ? "&lic=" + st.lic : ""}`;

  // ---------- which file to take ----------
  // The rule in guide.html#quant: Q4_K_M (else the smallest file of at least 4 bits); the 8-bit file for
  // step-by-step reasoning when it fits; under 4 bits only when nothing else fits. Models without GGUF
  // files keep the file the atlas picked for the device.
  function candidates(tier) {
    const c = st.m.cells.find((x) => x.compute_tier === tier && x.sub_area === st.task) || st.m.cells.find((x) => x.compute_tier === tier);
    if (!c || !c.best_variant_id) return { cell: c, recs: [] };
    const by = new Map(st.m.records.map((r) => [r.id, r]));
    return { cell: c, recs: [c.best_variant_id, ...(c.alternatives || [])].map((i) => by.get(i)).filter((r) => r && fits(r.compute_fit?.[tier])) };
  }
  function pick(tier) {
    const { cell, recs } = candidates(tier);
    if (!recs.length) return null;
    const best = recs.find((r) => r.id === cell.best_variant_id) || recs[0];
    let gguf = recs.filter((r) => r.quant_method === "gguf");
    if (!gguf.length) return { rec: best, cell, larger: null };
    const easy = gguf.filter((r) => r.compute_fit[tier] === "fits");
    const all = gguf; if (easy.length) gguf = easy;
    const type = (t) => gguf.find((r) => String(r.quant_type).toUpperCase() === t);
    const up = [...gguf].sort((a, b) => bits(a) - bits(b));
    const rec = (st.task === "text.reasoning" && type("Q8_0")) || type("Q4_K_M") || up.find((r) => nominal(r) >= 4) || up[up.length - 1];
    const larger = [...all].sort((a, b) => bits(b) - bits(a))[0];
    const q4 = type("Q4_K_M");
    return { rec, cell, larger: bits(larger) > bits(rec) ? larger : null, faster: q4 && q4 !== rec ? q4 : null };
  }
  // Why nothing fits: too big, or no file in a format that device runs.
  function whyNot(tier) {
    const t = st.meta.tiers.find((x) => x.id === tier);
    const fit = st.m.records.map((r) => r.compute_fit?.[tier]);
    if (fit.includes("unknown")) return { key: "unknown", text: "Not known: the atlas could not work out how much memory it needs." };
    if (fit.some(fits)) return { key: "low", text: "Only files squeezed below 3.5 bits fit, and the atlas does not recommend those." };
    const mem = st.m.records.map((r) => r.min_mem_gb).filter((x) => x != null);
    if (mem.length && t?.usable_mem_gb != null && Math.min(...mem) <= t.usable_mem_gb) return { key: "format", text: "The atlas lists no file in a format this device can run." };
    return { key: "no", text: mem.length && t?.usable_mem_gb != null ? `Too big: the smallest file needs about ${gb(Math.min(...mem))} of memory, and this device can spare about ${gb(t.usable_mem_gb)}.` : "Does not fit." };
  }

  const fileUrl = (r) => `${hf(r.variant_repo_id || r.model_id)}${r.variant_file ? "/blob/main/" + r.variant_file.split("/").map(encodeURIComponent).join("/") : ""}`;
  const fileLabel = (r) => (r.quant_method === "torch_dynamic" ? "Original, shrunk to 8 bits while loading" : isOriginal(r) ? `Original${r.quant_type ? ` (${r.quant_type})` : ""}` : r.quant_type || r.id.split("::").pop());
  function command(p) {
    const c = p.cell?.run?.command, best = st.m.records.find((r) => r.id === p.cell?.best_variant_id);
    if (!c || !best || best.quant_method !== p.rec.quant_method) return "";
    return c.replace("<file.gguf>", (p.rec.variant_file || "model.gguf").split("/").pop()).replace("<repo>", p.rec.variant_repo_id || p.rec.model_id)
      .replace("<cores>", String(st.meta.tiers.find((t) => t.id === p.cell.compute_tier)?.cpu_cores || 4)).replace("<text>", '"Hello"');
  }

  // ---------- sections ----------
  const taskMeta = (id) => { for (const a of st.meta.areas) for (const s of a.sub_areas) if (s.id === id) return { ...s, area: a.name }; return { id, name: id, metrics: [] }; };
  const metricName = (id) => { for (const a of st.meta.areas) for (const s of a.sub_areas) for (const m of s.metrics || []) if (m.id === id) return m.name; return CONTEXT_METRICS[id] || id; };
  const tierName = (id) => st.meta.tiers.find((t) => t.id === id)?.name || id;
  const nFit = () => st.meta.tiers.filter((t) => candidates(t.id).recs.length).length;

  function header() {
    const r = st.orig, tasks = [r.sub_area, ...(r.secondary_sub_areas || [])];
    const org = st.id.split("/")[0], when = day(r.release_date), n = nFit(), total = st.meta.tiers.length;
    const lic = { A: "Its license allows commercial use.", B: "Its license allows commercial use if you meet some conditions.", C: "Its license allows commercial use, but versions you publish must stay under the same license.",
      D: "Its license does not allow commercial use.", E: "The atlas has not checked its license yet, so read it before you use the model in a product." }[r.license_tier] || "";
    // Larger comparison models have no per-device rows, only the fit of the original file.
    const vals = Object.values(r.compute_fit || {}), on = st.meta.tiers.filter((t) => fits(r.compute_fit?.[t.id])).map((t) => t.name);
    const fitLine = r.role === "reference" ? `${on.length ? `The original fits only on: ${esc(on.join(", "))}.` : vals.includes("unknown") ? "The atlas could not work out how much memory it needs." : "It is too big for the devices the atlas covers."} It is listed for comparison with smaller models.`
      : n ? `It fits ${n === total ? `all ${total}` : `${n} of the ${total}`} device types the atlas covers.` : "None of the device types the atlas covers is known to run it.";
    return `<h1>${esc(shortName(st.id))}</h1>
      <p class="small muted">${esc(st.id)}</p>
      <p class="m-sum">A ${r.params_total ? `${size(r.params_total)}-parameter ` : ""}model for ${esc(taskMeta(tasks[0]).name.replace(/^([A-Z])(?=[a-z])/, (c) => c.toLowerCase()))}, published by ${esc(org)}${when ? ` in ${when}` : ""}. ${fitLine} ${lic}</p>
      <div class="m-actions"><a class="btn-primary" href="${esc(hf(st.id))}" target="_blank" rel="noopener">Open on Hugging Face</a>
        ${st.hasDemo ? `<a href="demo/#model=${encodeURIComponent(st.id)}">Try it live in your browser</a>` : ""}
        ${window.ATLAS_TRAY?.button(st.id) || ""}
        <button type="button" id="copy">Copy link to this page</button></div>`;
  }

  function deviceBox() {
    if (!st.m.cells.length) return "";
    const p = pick(st.hw), t = st.meta.tiers.find((x) => x.id === st.hw);
    const opts = st.meta.tiers.map((x) => `<option value="${esc(x.id)}"${x.id === st.hw ? " selected" : ""}>${esc(x.name)}</option>`).join("");
    let body;
    if (!p) body = `<p class="m-verdict"><strong>${{ unknown: "Not known", low: "Not recommended", format: "No" }[whyNot(st.hw).key] || "No"}.</strong> ${esc(whyNot(st.hw).text)}</p>
      <p class="small"><a href="${esc(homeUrl())}">See models for this task that do fit</a></p>`;
    else {
      const r = p.rec, tight = r.compute_fit[st.hw] === "tight", s = r.speed?.[st.hw], cmd = command(p);
      const lowBits = !isOriginal(r) && !r.native_low_bit && r.quant_method === "gguf" && nominal(r) < 4;
      body = `<p class="m-verdict"><strong>${tight ? "Yes, but only just." : "Yes, it fits."}</strong> ${tight ? "Close other programs first." : ""} ${lowBits ? "Only strongly shrunk files (under 4 bits) fit, so expect a clear loss of quality." : ""}</p>
        <dl class="m-facts">
          <div><dt>File to get</dt><dd>${ext(fileUrl(r), esc(fileLabel(r)))}<br><span class="small">${gb(r.disk_gb)} download</span></dd></div>
          <div><dt>Memory it needs</dt><dd>about ${gb(r.min_mem_gb)} ${ev(r.evidence?.min_mem_gb)}<br><span class="small">this device can spare about ${gb(t.usable_mem_gb)}</span></dd></div>
          <div><dt>Speed</dt><dd>${s ? `${LAB.speed(s.metric, s.value) ? `${esc(LAB.speed(s.metric, s.value))}<br>` : ""}<span class="small">${speedText(s)}</span>` : '<span class="muted">not measured yet</span>'}${s?.evidence_level === "MEASURED" && s.hardware ? `<br><span class="small">on ${esc(s.hardware)}</span>` : ""}</dd></div>
        </dl>
        ${p.larger ? `<p class="small">Have room to spare? The ${ext(fileUrl(p.larger), esc(fileLabel(p.larger)))} file (${gb(p.larger.disk_gb)}) also fits${p.larger.compute_fit[st.hw] === "tight" ? ", just," : ""} and stays closer to the original${p.larger.speed?.[st.hw] ? `, at ${speedText(p.larger.speed[st.hw])}` : ""}.</p>` : ""}
        ${p.faster ? `<p class="small">This is the 8-bit file, because step-by-step reasoning loses the most in smaller ones (<a href="guide.html#eight-bit">why</a>). Too slow? The ${ext(fileUrl(p.faster), esc(fileLabel(p.faster)))} file (${gb(p.faster.disk_gb)}) also fits${p.faster.speed?.[st.hw] ? `, at ${speedText(p.faster.speed[st.hw])}` : ""}.</p>` : ""}
        <details class="small m-run"><summary>How to run it</summary>${window.ATLAS_RUN.html(r, st.hw, st.task, st.hasDemo, false, 2)}
        ${cmd ? `<p>Or, with ${esc(p.cell.run.backend)}:</p><pre>${esc(cmd)}</pre>` : ""}</details>`;
    }
    return `<section class="m-device" id="device" aria-label="On your device"><label>Will it run on <select id="hw">${opts}</select></label>
      ${DEV?.example(t) ? `<p class="small muted">For example: ${esc(DEV.example(t))}</p>` : ""}${body}</section>`;
  }

  function devices() {
    if (!st.m.cells.length) return "";
    const rows = st.meta.tiers.map((t) => {
      const p = pick(t.id), mine = t.id === st.hw ? ' class="mine"' : "";
      if (!p) { const w = whyNot(t.id); return `<tr${mine}><th scope="row">${esc(t.name)}</th><td data-l="Fits"><span class="fit ${w.key === "unknown" ? "unknown" : "no"}">${w.key === "unknown" ? "? Not known" : "✗ No"}</span></td><td colspan="3" class="small muted">${esc(w.text)}</td></tr>`; }
      const r = p.rec, f = r.compute_fit[t.id];
      return `<tr${mine}><th scope="row">${esc(t.name)}</th><td data-l="Fits"><span class="fit ${f}">${f === "tight" ? "! Just" : "✓ Yes"}</span></td>
        <td data-l="File">${esc(fileLabel(r))}</td><td data-l="Memory">${gb(r.min_mem_gb)}</td><td data-l="Speed">${speedText(r.speed?.[t.id]) || '<span class="muted">not measured yet</span>'}</td></tr>`;
    }).join("");
    return `<section id="devices"><h2>Which devices it fits</h2>
      <div class="table-wrap"><table class="stack"><thead><tr><th>Device</th><th>Fits?</th><th>File to get</th><th>Memory needed</th><th>Speed</th></tr></thead><tbody>${rows}</tbody></table></div>
      <p class="small muted">Memory and fit are ${ev("PREDICTED")}${st.orig.area === "text" ? ", for a few pages of text at once (4,096 tokens). Longer inputs need more" : ""}. <a href="guide.html#fit-rule">How the atlas decides that a model fits</a>. File choice follows the <a href="guide.html#quant">guide's rule</a>.</p></section>`;
  }

  // The smallest device of each kind that runs the model, or about how much memory it takes when none does.
  const KIND = { cpu: "Laptop or PC without a graphics card", apple: "Mac", gpu: "PC with a graphics card", mobile: "Phone", sbc: "Raspberry Pi or similar", jetson: "Jetson AI board" };
  const Q4_BITS = 4.85; // average bits per number of Q4_K_M files, as in app.js
  function machine() {
    const r = st.orig, best = new Map();
    for (const t of [...st.meta.tiers].sort((a, b) => a.usable_mem_gb - b.usable_mem_gb)) {
      const p = st.m.cells.length ? pick(t.id) : null;
      const rec = p?.rec || (!st.m.cells.length && fits(r.compute_fit?.[t.id]) ? r : null);
      if (!rec) continue;
      const tight = rec.compute_fit[t.id] === "tight", had = best.get(t.class);
      if (!had || (had.tight && !tight)) best.set(t.class, { t, rec, tight }); // a comfortable fit beats a just-fits one
    }
    let body;
    if (best.size) body = `<ul class="m-need">${Object.keys(KIND).filter((k) => best.has(k)).map((k) => {
      const { t, rec, tight } = best.get(k);
      return `<li><strong>${esc(KIND[k])}:</strong> ${t.vram_gb || t.ram_gb} GB${tight ? ", and only just" : ""}, with the ${ext(fileUrl(rec), esc(fileLabel(rec)))} file (needs about ${gb(rec.min_mem_gb)})</li>`;
    }).join("")}</ul><p class="small muted">Smallest size the atlas checks for each kind of device. Kinds not listed cannot run it, or the atlas does not know.</p>`;
    else {
      // The conversation memory and program overhead are what the original needs beyond its own file size.
      const extra = r.min_mem_gb != null && r.disk_gb != null ? Math.max(0, r.min_mem_gb - r.disk_gb) : null;
      const q4 = r.area === "text" && extra != null && r.params_total ? r.params_total * Q4_BITS / 8 / 1e9 + extra : null;
      // A computer can spare about three quarters of its memory (config/compute_tiers.yaml: 12 of 16 GB).
      const need = q4 && q4 < r.min_mem_gb ? q4 : r.min_mem_gb, ram = [16, 32, 64, 128].find((x) => need <= 0.75 * x);
      body = r.min_mem_gb == null ? "<p>The atlas could not work out how much memory this model needs.</p>"
        : `<p>None of the ${st.meta.tiers.length} device types the atlas checks is known to run it. The original needs about <strong>${gb(r.min_mem_gb)}</strong> of memory${q4 && q4 < r.min_mem_gb ? `; a 4-bit file, if someone shares one, would need about <strong>${gb(q4)}</strong>` : ""} ${ev("PREDICTED")}. ${ram ? `Look for a computer with at least ${ram} GB of memory.` : "That takes a server, your own or a rented one."}</p>`;
    }
    return `<section id="machine"><h2>What machine do I need?</h2>${body}</section>`;
  }

  // What the model's own files say it can do. Stated, not tested: every row names where it was read.
  function features() {
    const f = st.links?.features, lang = st.links?.languages;
    const from = (k) => ({ template: `says its ${ext(hf(st.id) + "/tree/main", "chat template")}`, tags: `says its ${ext(hf(st.id), "model page")}` }[f.from?.[k]] || "");
    const row = (name, what, val, src) => `<tr><th scope="row">${name}<div class="small muted">${what}</div></th><td data-l="Stated">${val}</td><td data-l="Where" class="small">${src}</td></tr>`;
    const unk = '<span class="muted">Not stated</span>', rows = [];
    if (f) {
      rows.push(row("Tool calling", "can ask your program to run a function, such as a search", f.tools ? "✓ Yes" : f.tools === false ? "✗ Not in its chat template" : unk, from("tools")));
      rows.push(row("Thinking mode", "works through a problem step by step before it answers", { switch: "✓ Yes, can be turned on or off", yes: "✓ Yes" }[f.thinking] || unk, from("thinking")));
      rows.push(row("Structured output", "answers in a format you define, such as JSON", f.json ? "✓ Yes" : unk, f.json ? from("json") : "Many programs that run models can enforce a format themselves"));
    }
    if (lang) {
      const l = lang.names, page = ext(hf(st.id), "model page");
      rows.push(row("Languages", "", esc(l.slice(0, 12).join(", ")) + (l.length > 12 ? ` and ${l.length - 12} more` : ""),
        { listed: `listed on its ${page}`, text: `named in the text of its ${page}`, base: "stated by the model it is built on, not by this one" }[lang.from]));
    }
    if (!rows.length) return "";
    return `<section id="features"><h2>What it says it can do</h2><div class="table-wrap"><table class="stack"><thead><tr><th>Feature</th><th>Stated?</th><th>Where</th></tr></thead><tbody>${rows.join("")}</tbody></table></div>
      <p class="small muted">${ev("PUBLISHED")} These are the maker's own statements${f ? `, read ${esc(f.read)}` : ""}. The atlas has not tested how well they work.</p></section>`;
  }

  // Best score of a task among this model's files: the original first, else the highest file score.
  function taskScore(task) {
    const o = st.orig.norm_score?.[task];
    if (o?.value != null) return { ns: o, rec: st.orig };
    let best = null;
    for (const r of st.m.records) { const n = r.norm_score?.[task]; if (n?.value != null && (!best || n.value > best.ns.value)) best = { ns: n, rec: r }; }
    return best;
  }
  function tasks() {
    const ids = [...new Set([st.orig.sub_area, ...(st.orig.secondary_sub_areas || [])])];
    const refs = st.index.references || [];
    const card = (id, i) => {
      const t = taskMeta(id), s = taskScore(id), ref = refs.find((x) => x.sub_area === id && x.frontier === "overall");
      const base = /not_scored_base/.test(st.orig.norm_score?.[id]?.method || "");
      const isRef = ref?.model_id === st.id;
      const score = s ? `<p><span class="scorebar" aria-hidden="true"><span style="width:${Math.min(100, Math.max(0, Math.round(s.ns.value)))}%"></span></span><strong>${Math.round(s.ns.value)}%</strong> ${ev(s.ns.evidence_level)}</p>
        <p class="small muted">${isRef ? "This is the model the atlas compares others with for this task." : ref ? `of ${ref.reference_scope === "measured_edge" ? "the best small model measured here" : "the best open model"}, <a href="${esc(pageUrl(ref.model_id, st.hw))}">${esc(shortName(ref.model_id))}</a>.` : ""}
        ${s.rec !== st.orig ? ` Score of the ${esc(fileLabel(s.rec))} file.` : ""}${t.proxy_of ? ` This score comes from ${esc(taskMeta(t.proxy_of).name.toLowerCase())} tests, not from a test of this task.` : ""}${s.ns.coverage < 1 && !t.proxy_of ? " Based on some of this task's benchmarks, not all." : ""}</p>`
        : `<p class="muted">${base ? "Not scored: this is a base model, meant to be trained further rather than used as it is." : "No score yet"}</p>`;
      return `<div class="m-task"><h3>${esc(t.name)}${i === 0 && ids.length > 1 ? ' <span class="small muted">main task</span>' : ""}</h3><p class="small">${esc(t.definition || "")}</p>${score}</div>`;
    };
    return `<section id="tasks"><h2>What it is for</h2><div class="m-tasks">${ids.map(card).join("")}</div></section>`;
  }

  // ---------- raw results with sources ----------
  // "repo:<path>" = this project's own repository, resolved through config.js.
  const srcUrl = (u) => (u && u.startsWith("repo:") ? (window.ATLAS_CONFIG?.repoUrl ? `${window.ATLAS_CONFIG.repoUrl}/${u.slice(5)}` : "") : u);
  function sourceLink(r, sid) {
    const s = (r.sources || []).find((x) => x.id === sid);
    if (!s) return "";
    const u = srcUrl(s.url), t = esc(s.title || s.kind);
    return u ? ext(u, t) : t;
  }
  function rawValue(s) {
    const v = s.value;
    if (typeof v !== "number") return esc(v);
    if (s.unit === "fraction") return `${+(v * 100).toFixed(1)}%`;
    if (s.unit === "percent") return `${+v.toFixed(1)}%`;
    if (s.unit === "elo") return `${Math.round(v)} points`;
    if (s.unit === "points_0_1000") return `${Math.round(v)} of 1000`;
    if (s.unit === "mos_1_5") return `${v.toFixed(2)} of 5`;
    return String(+v.toPrecision(3));
  }
  function scores() {
    const rows = [];
    for (const r of [st.orig, ...st.m.records.filter((x) => x !== st.orig)]) for (const s of Object.values(r.raw_scores || {})) {
      rows.push(`<tr><th scope="row">${esc(metricName(s.metric))}<div class="small muted">${s.higher_is_better === false ? "lower is better" : "higher is better"}</div></th>
        <td data-l="Result"><strong>${rawValue(s)}</strong> ${ev(s.evidence_level)}</td><td data-l="File">${esc(fileLabel(r))}</td>
        <td data-l="Source">${sourceLink(r, s.source)}${s.as_of ? ` <span class="small muted">${esc(s.as_of)}</span>` : ""}${s.settings ? `<details class="small"><summary>Test settings</summary>${esc(s.settings)}</details>` : ""}</td></tr>`);
    }
    if (!rows.length) return `<section id="scores"><h2>Test results</h2><p class="muted">The atlas has no benchmark result for this model yet. That says nothing about how good it is.</p></section>`;
    return `<section id="scores"><h2>Test results and where they come from</h2>
      <div class="table-wrap"><table class="stack"><thead><tr><th>Benchmark</th><th>Result</th><th>File tested</th><th>Source</th></tr></thead><tbody>${rows.join("")}</tbody></table></div>
      <p class="small muted">${ev("MEASURED")} run by this project. ${ev("PUBLISHED")} taken from the source named. ${ev("PREDICTED")} worked out by this project. <a href="guide.html#scores">How to read a score</a>.</p></section>`;
  }

  // ---------- files ----------
  const LADDER_TIER = "cpu_4c_16g"; // the tier of the project's test machine
  function files() {
    const rs = [...st.m.records].sort((a, b) => (isOriginal(b) - isOriginal(a)) || bits(b) - bits(a));
    const anyRet = rs.some((r) => r.quality_retained_pct?.value != null);
    // Retention is relative to the original, or to the 8-bit file where the original was too big to run.
    const retRef = rs.map((r) => r.quality_retained_pct?.vs).find(Boolean);
    const refRec = rs.find((r) => r.id === retRef);
    const anySp = rs.some((r) => r.speed?.[LADDER_TIER]?.evidence_level === "MEASURED");
    const chosen = st.m.cells.length ? pick(st.hw)?.rec : null;
    const body = rs.map((r) => {
      const f = r.compute_fit?.[st.hw], q = r.quality_retained_pct, sp = r.speed?.[LADDER_TIER];
      return `<tr${r === chosen ? ' class="mine"' : ""}><th scope="row">${ext(fileUrl(r), esc(fileLabel(r)))}${r === chosen ? ' <span class="small muted">suggested</span>' : ""}<div class="small muted">${r.variant_repo_id !== st.id ? `shared by ${esc(r.variant_repo_id.split("/")[0])}` : `from ${esc(st.id.split("/")[0])}`}</div></th>
        <td data-l="Bits per number">${isOriginal(r) && r.bits_per_weight == null ? "" : esc(num(bits(r)))}</td><td data-l="Download">${gb(r.disk_gb)}</td><td data-l="Memory">${r.min_mem_gb != null ? gb(r.min_mem_gb) : "?"}</td>
        ${st.m.cells.length ? `<td data-l="Fits your device"><span class="fit ${esc(f)}">${{ fits: "✓ Yes", tight: "! Just", no: "✗ No" }[f] || "? Not known"}</span></td>` : ""}
        ${anyRet ? `<td data-l="Quality kept">${q?.value != null ? `${num(q.value)}% ${ev(q.evidence_level)}` : r.id === retRef ? "100% (compared with)" : ""}</td>` : ""}
        ${anySp ? `<td data-l="Measured speed">${sp?.evidence_level === "MEASURED" ? speedText(sp) : ""}</td>` : ""}</tr>`;
    }).join("");
    const nq = rs.filter((r) => !isOriginal(r) && r.quant_method !== "torch_dynamic").length;
    return `<section id="files"><h2>Its files</h2>
      <p>${nq ? `The same model comes in ${nq} smaller, compressed ("quantized") file${nq === 1 ? "" : "s"} the atlas lists. Fewer bits per number means a smaller download, less memory and usually more speed, at some cost in quality.` : "The atlas lists no compressed (\"quantized\") download for this model."}</p>
      <div class="table-wrap"><table class="stack"><thead><tr><th>File</th><th>Bits per number</th><th>Download</th><th>Memory needed</th>${st.m.cells.length ? `<th>Fits ${esc(tierName(st.hw))}?</th>` : ""}${anyRet ? "<th>Quality kept</th>" : ""}${anySp ? "<th>Speed on a 4-core, 16 GB computer</th>" : ""}</tr></thead><tbody>${body}</tbody></table></div>
      ${anyRet ? `<p class="small muted">Quality kept: the file's score as a share of the score of ${refRec && !isOriginal(refRec) ? `the ${esc(fileLabel(refRec))} file` : "the original"}, on three multiple-choice tests (HellaSwag, WinoGrande, ARC-Challenge), after taking off what guessing alone would score. ${rs.some((r) => r.quality_retained_pct?.evidence_level === "PREDICTED") ? `${ev("PREDICTED")} values are typical for that file type, not a test of this model.` : ""}</p>` : ""}
      ${anySp ? '<p class="small muted">Measured speeds: average ± spread of repeated runs in one session. The test computers use several processor types, and speed varied more between them (17–27%) than within a session.</p>' : ""}</section>`;
  }

  function basics() {
    const r = st.orig, f = [];
    f.push(["Size", r.params_total ? `${size(r.params_total)} parameters ${ev(r.evidence?.params_total)}` : "not known"]);
    if (r.params_active && r.params_active < r.params_total) f.push(["Used at a time", `${size(r.params_active)} parameters<br><span class="small">mixture of experts: only part of the model works on each word</span>`]);
    if (r.context_length) f.push(["Longest input", `${Number(r.context_length).toLocaleString("en-US")} tokens`]);
    if (r.release_date) f.push(["Published", esc(r.release_date)]);
    f.push(["Family", esc(FAM.familyOf(r))]);
    f.push(["Access", r.gated_access ? "You must accept the terms on Hugging Face first" : "Open download"]);
    return `<section id="basics"><h2>The basics</h2><dl class="m-facts">${f.map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join("")}</dl></section>`;
  }

  function relRow([id, params, lic, task, score, level, role]) {
    if (params === undefined) return `<li>${ext(hf(id), esc(id))} <span class="small muted">not in the atlas</span></li>`;
    return `<li><a href="${esc(pageUrl(id, st.hw))}">${esc(id)}</a>
      <div class="small muted">${size(params)} · ${esc(taskMeta(task).name)}${score != null ? ` · ${Math.round(score)}% ${ev(level)}` : ""}${role === "reference" ? " · larger, for comparison" : ""} · ${LIC.badge(lic)}</div></li>`;
  }
  function family(L) {
    if (!L) return "";
    const list = (rows) => `<ul class="m-rel">${rows.map(relRow).join("")}</ul>`;
    const rest = (g) => (g.n > g.top.length ? `<p class="small muted">and ${g.n - g.top.length} more in the atlas.</p>` : "");
    const o = L.origin, near = o && (o.related || [o.base]), known = o?.related ? near.length > 1 : L.base?.[0]?.length > 1;
    const from = o && (known ? `<a href="${esc(pageUrl(near[0], st.hw))}">${esc(near[0])}</a>` : ext(hf(near[0]), esc(near[0])));
    const origin = !o ? "" : `<p>${o.kind === "reupload" ? `This is a copy of ${from}. ${o.evidence === "hash" ? "The weight files are identical." : "The weights are the same."}`
      : o.kind === "copy" ? `This is ${from} converted to another format or precision, not a different model.`
      : o.related ? `Its publisher names no base model. Its weights are very close to those of ${from}, so the two were probably made from the same earlier model, or one from the other.`
      : `Its publisher names no base model, but its weights are very close to those of ${from}, so it was probably made from it or from a close relative.`}</p>`;
    return `<section id="family"><h2>Family</h2>${origin}
      ${L.base ? `<h3>Built on</h3>${list(L.base)}` : ""}
      ${L.siblings ? `<h3>Same family, other sizes and versions (${L.siblings.n})</h3>${list(L.siblings.top)}${rest(L.siblings)}` : ""}
      ${L.derived ? `<h3>Built on this model (${L.derived.n})</h3>${list(L.derived.top)}${rest(L.derived)}` : ""}
      <p class="small muted">"Built on" is what each model's own page on Hugging Face says, or what we found by comparing the weights. Scores are for each model's main task, so compare them only within one task.</p></section>`;
  }

  function sources() {
    const seen = new Map();
    for (const r of st.m.records) for (const s of r.sources || []) if (!seen.has(s.url + s.title)) seen.set(s.url + s.title, `<li>${sourceLink({ sources: [s] }, s.id)}${s.accessed ? ` <span class="muted">read ${esc(s.accessed)}</span>` : ""}</li>`);
    const notes = [...new Set(st.m.records.map((r) => r.notes).filter(Boolean))];
    return `<section id="sources"><details class="small"><summary>All sources and data notes (${seen.size})</summary><ul>${[...seen.values()].join("")}</ul>
      ${notes.length ? `<p>Notes in the data:</p><ul>${notes.map((n) => `<li>${esc(n)}</li>`).join("")}</ul>` : ""}</details>
      <p class="small muted">Last checked ${esc(st.orig.last_checked)}.</p></section>`;
  }

  // ---------- page ----------
  function render() {
    $("model").innerHTML = header() + deviceBox() + tasks() + features() + basics() + machine() + devices() + scores() + files()
      + `<section id="license"><h2>License</h2><div class="lic-card">${LIC.card(st.orig, st.licenses)}</div></section>` + family(st.links) + sources();
    $("back").href = homeUrl();
    const hw = $("hw");
    if (hw) hw.onchange = () => {
      st.hw = hw.value; DEV?.save(st.hw);
      const u = new URL(location.href); u.searchParams.set("hw", st.hw); history.replaceState(null, "", u.search.replace(/%2F/g, "/") + u.hash);
      render(); $("hw").focus();
    };
    $("copy").onclick = async () => {
      const u = new URL(pageUrl(st.id), location.href).href;
      try { await navigator.clipboard.writeText(u); $("copy").textContent = "Link copied"; } catch { window.prompt("Copy this link:", u); }
    };
  }
  async function notFound(id) {
    const q = shortName(id || "").toLowerCase();
    const near = q ? (await DATA.list()).filter((m) => m[0].toLowerCase().includes(q)).slice(0, 8) : [];
    document.title = "Model not found · Open-Weight Model Atlas";
    $("model").innerHTML = `<h1>${id ? "This model is not in the atlas" : "No model chosen"}</h1>
      ${id ? `<p>The atlas has no model called <strong>${esc(id)}</strong>. It may have been renamed or removed. You can still ${ext(hf(id), "look for it on Hugging Face")}.</p>` : ""}
      ${near.length ? `<p>Close matches:</p><ul>${near.map((m) => `<li><a href="${esc(pageUrl(m[0]))}">${esc(m[0])}</a></li>`).join("")}</ul>` : ""}
      <p><a href="index.html">Find a model by task and device</a></p>`;
  }
  const optional = (url) => fetch(url).then((r) => (r.ok ? r.json() : null)).catch(() => null);

  async function init() {
    const q = new URLSearchParams(location.search);
    let id = (q.get("id") || "").trim();
    if (!id) return notFound("");
    const [meta, index] = await Promise.all([DATA.meta(), DATA.index()]);
    let m = await DATA.load(id);
    if (!m) { // same name in another letter case
      const hit = index.models.find((x) => x[0].toLowerCase() === id.toLowerCase());
      if (hit) m = await DATA.load((id = hit[0]));
    }
    if (!m) return notFound(id);
    const orig = m.records.find(isOriginal) || m.records[0];
    const known = (t) => t && meta.tiers.some((x) => x.id === t);
    const own = [orig.sub_area, ...(orig.secondary_sub_areas || [])];
    LAB.apply(meta); // plain task and device names, as on the home page
    Object.assign(st, { id, m, orig, meta, index, lic: /^([A-E]{1,5}|none)$/.exec(q.get("lic"))?.[0], task: own.includes(q.get("task")) ? q.get("task") : orig.sub_area,
      hw: [q.get("hw"), DEV?.saved(), DEV?.guess()?.tier, meta.edge?.fit_tiers?.[0]].find(known) || meta.tiers[0].id });
    document.title = `${shortName(id)}: fit, scores, speed and license · Open-Weight Model Atlas`;
    document.querySelector('meta[name="description"]').content = `${id}: which devices it fits, its scores with sources, speed, license, files and family.`;
    $("snapshot").textContent = `Snapshot ${index.atlas_version}, built ${String(index.generated_at).slice(0, 10)}.`;
    render();
    // Family, license clauses, and the demo list are extras: the page is complete without them.
    const [links, licenses, demo] = await Promise.all([optional(`data/links/${DATA.shardOf(id)}.json`), LIC.load(), optional("data/demo_models.json")]);
    Object.assign(st, { links: links?.[id], licenses, hasDemo: !!demo?.models?.some((x) => x.atlas_model_id === id) });
    render();
    if (location.hash.length > 1) document.getElementById(location.hash.slice(1))?.scrollIntoView();
  }
  init().catch((e) => { $("model").innerHTML = `<p class="error">Could not load this model: ${esc(e.message)}</p>`; });
})();
