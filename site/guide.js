// Docs-style navigation: one section at a time, chosen from the left menu or the URL hash.
(() => {
  document.documentElement.classList.add("js");
  const main = document.querySelector(".doc-main");
  if (!main) return;
  const secs = [...main.querySelectorAll(":scope > section")];
  const links = [...document.querySelectorAll(".doc-nav a")];
  const title = (s) => links.find((a) => a.getAttribute("href") === "#" + s.id)?.textContent.replace(/^\d+/, "") || s.id;
  secs.forEach((s, i) => {
    const prev = secs[i - 1], next = secs[i + 1];
    const nav = document.createElement("nav");
    nav.className = "doc-pager"; nav.setAttribute("aria-label", "Previous and next");
    nav.innerHTML = (prev ? `<a class="prev" href="#${prev.id}"><small>Previous</small>${title(prev)}</a>` : "") +
      (next ? `<a class="next" href="#${next.id}"><small>Next</small>${title(next)}</a>` : "");
    s.appendChild(nav);
  });
  const toc = document.getElementById("doc-toc");
  const wide = matchMedia("(min-width: 861px)");
  const fitToc = () => { if (toc) toc.open = wide.matches; };
  fitToc(); wide.addEventListener?.("change", fitToc);
  const show = (scroll) => {
    let id = location.hash.slice(1);
    try { id = decodeURIComponent(id); } catch { /* malformed link: show the first step */ }
    const target = id && document.getElementById(id);
    const sec = (target && secs.find((s) => s.contains(target))) || secs[0];
    secs.forEach((s) => s.classList.toggle("on", s === sec));
    links.forEach((a) => a.setAttribute("aria-current", a.getAttribute("href") === "#" + sec.id ? "true" : "false"));
    if (scroll) {
      if (target && target !== sec) target.scrollIntoView();
      else window.scrollTo(0, 0);
      if (!wide.matches && toc) toc.open = false;
    }
  };
  show(false);
  addEventListener("hashchange", () => show(true));
})();

// "How to pick a model" (guide.html). Every number on the page is read from the published site data:
// data/meta.json (devices, tasks, edge limit), data/kits.json (top picks per device, task and license; the quick
// finder's data), data/family.json (measured quantization cost) and data/pareto.json (dominated models).
// The worked examples are the paper's end-user queries (paper/analyses.py QUERIES), answered from kits.json.
(function () {
  "use strict";
  const LIC = window.ATLAS_LIC;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (e) => `<span class="ev ${esc(String(e || "predicted").toLowerCase())}">${esc(String(e || "PREDICTED").toUpperCase())}</span>`;
  const gb = (x) => (x == null ? "?" : x < 1 ? `${Math.round(x * 1024)} MB` : `${x.toFixed(1)} GB`);
  const fmtB = (p) => (p >= 1e9 ? `${+(p / 1e9).toFixed(1)}B` : `${Math.round(p / 1e6)}M`);
  const num = (v) => (v >= 100 ? Math.round(v) : v >= 10 ? v.toFixed(0) : v >= 1 ? v.toFixed(1) : v.toFixed(2));
  const pct = (v) => `${Math.round(v)}%`;
  // p-th percentile (0-100), linear between ranks; used to show the spread, not only the median.
  const pctl = (a, p) => { const s = a.filter((x) => x != null && isFinite(x)).sort((x, y) => x - y); if (!s.length) return null;
    const k = (s.length - 1) * p / 100, lo = Math.floor(k), hi = Math.ceil(k); return s[lo] + (s[hi] - s[lo]) * (k - lo); };
  // "most between 95% and 101%, lowest 88%": 10th-90th percentile and the minimum.
  const spread = (a) => (a.length >= 5 ? `; most between ${pct(pctl(a, 10))} and ${pct(pctl(a, 90))}, lowest ${pct(Math.min(...a))}` : "");
  const median = (a) => { const s = a.filter((x) => x != null && isFinite(x)).sort((x, y) => x - y); const n = s.length;
    return n ? (n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2) : null; };
  const isFull = (q) => !q || /^(none|bf16|f32|fp16|f16|fp32)$/i.test(q);
  const UNIT = { gen_tok_s: "tokens/s", pp_tok_s: "prompt tokens/s", rtfx: "× real time", images_s: "images/s", texts_s: "texts/s",
    pairs_s: "pairs/s", s_per_image: "s per image", s_per_video: "s per clip", tok_s: "tokens/s" };

  // The paper's worked end-user queries (paper/analyses.py QUERIES): question, task, device tier, license need.
  const EXAMPLES = [
    { q: "I want a private chat assistant on my 8 GB MacBook, and I may use it at work.", task: "text.chat", tier: "apple_8g", lic: "commercial" },
    { q: "I want to transcribe recordings on a Raspberry Pi 5 with 4 GB.", task: "speech.asr", tier: "sbc_4g", lic: "any" },
    { q: "I want to read scanned documents on a phone with 8 GB.", task: "vision.ocr_document", tier: "phone_8g", lic: "any" },
    { q: "I want to search my company's documents on a 16 GB office PC.", task: "retrieval.embeddings", tier: "cpu_4c_16g", lic: "commercial" },
    { q: "I want to make images on a 16 GB PC without a graphics card.", task: "imagegen.t2i", tier: "cpu_4c_16g", lic: "any" },
    { q: "I want a voice-over in my own voice for a product, on a 16 GB Mac.", task: "speech.voice_cloning", tier: "apple_16g", lic: "commercial" },
  ];

  let META, K, F, P, tierById = {}, subName = {};
  const mem = (t) => t.vram_gb || t.ram_gb || 0;

  function speed(sp) {
    if (!sp) return '<span class="muted">not in the atlas yet</span>';
    return `${esc(num(sp.v))} ${esc(UNIT[sp.u] || sp.u || "")}${isFull(sp.q) ? "" : ` <span class="muted">(${esc(sp.q)} file)</span>`} ${ev(sp.ev)}`;
  }

  // Tasks the device picks do not rank (tools/build_kits.py ROUTABLE_SKIP), so "of N" can differ from the task count.
  function skipped() {
    const inKit = new Set(K.sub_areas);
    const out = META.areas.flatMap((a) => a.sub_areas).filter((s) => s.scope === "v1" && !inKit.has(s.id)).map((s) => s.name);
    return out.length ? ` The device picks do not rank ${esc(out.join(", "))}, so the table counts ${K.sub_areas.length} tasks.` : "";
  }

  function devices() {
    const fit = new Set(META.edge?.fit_tiers || []);
    const rows = [...META.tiers].sort((a, b) => mem(a) - mem(b) || a.name.localeCompare(b.name)).map((t) => {
      const c = K.kits[`${t.id}|commercial`], a = K.kits[`${t.id}|any`];
      return `<tr class="${fit.has(t.id) ? "edge-row" : ""}"><th scope="row">${esc(t.name)}</th>
        <td class="small muted rep">${esc(window.ATLAS_DEVICE ? window.ATLAS_DEVICE.example(t) : t.representative || "")}</td>
        <td class="num">${a ? `${a.covered} of ${a.of}` : "?"}</td>
        <td class="num">${c ? `${c.covered} of ${c.of}` : "?"}</td>
        <td class="num">${c?.median_best != null ? pct(c.median_best) : "–"}</td>
        <td class="nowrap"><a class="pill" href="kit.html#tier=${encodeURIComponent(t.id)}&lic=commercial">See picks</a></td></tr>`;
    }).join("");
    $("g-devices").innerHTML = `<thead><tr><th scope="col">Device</th><th scope="col" class="rep">For example</th>
      <th scope="col" class="num">Tasks with a model that fits</th><th scope="col" class="num">…that is commercially usable (license tier A or B)</th>
      <th scope="col" class="num">Typical best score</th><th scope="col">Picks</th></tr></thead><tbody>${rows}</tbody>`;
    $("g-devices").insertAdjacentHTML("afterend", `<p class="small muted">"Typical best score" is the median, over the tasks covered,
      of the best commercially usable model's score (% of the best open model of any size). A model fits when a file of 4 bits or more fits the device.${skipped()}</p>`);
    const e = META.edge || {};
    const et = tierById[(e.fit_tiers || [])[0]];
    if (et) $("g-edge-tier").textContent = (et.on || et.name).replace(/^an? /, "");
    // A fit-tier edge set: max_params is only a hard ceiling; the practical size at 4-bit is about 9B.
    if (e.max_params && !e.fit_tiers?.length) $("g-edge-size").textContent = `about ${fmtB(e.max_params)} parameters`;
  }

  function tasks() {
    const inKit = new Set(K.sub_areas);
    const areas = META.areas.map((a) => ({ name: a.name, subs: a.sub_areas.filter((s) => s.scope === "v1") })).filter((a) => a.subs.length);
    const n = areas.reduce((x, a) => x + a.subs.length, 0);
    for (const a of META.areas) for (const s of a.sub_areas) subName[s.id] = s.name;
    $("g-ntasks").textContent = `${n} tasks`;
    $("g-nareas").textContent = `${areas.length} areas`;
    $("g-tasklist").insertAdjacentHTML("beforeend", areas.map((a) => `<p><strong>${esc(a.name)}</strong></p><ul>${a.subs.map((s) =>
      `<li>${inKit.has(s.id) ? `<a href="index.html#q=${encodeURIComponent((META.edge?.fit_tiers || [])[0] || "")},${encodeURIComponent(s.id)},commercial">${esc(s.name)}</a>` : esc(s.name)}</li>`).join("")}</ul>`).join(""));
  }

  function licenses() {
    if (!LIC) return;
    const T = LIC.TIERS;
    $("g-lic").innerHTML = `<div class="lic-guide">${Object.keys(T).map((k) => `<div class="lic-guide-row${"AB".includes(k) ? " ab" : ""}">
      <div>${LIC.badge(k, null, true)}${"AB".includes(k) ? '<div class="small muted">Commercially usable</div>' : ""}</div>
      <div><p><strong>You can:</strong> ${esc(T[k].can)}</p><p><strong>Watch for:</strong> ${esc(T[k].watch)}</p></div></div>`).join("")}</div>`;
  }

  function quant() {
    const full = F.text.filter((m) => m.reference === "BF16" || m.reference === "F16");
    const at = (q) => full.map((m) => m.retained?.[q]).filter((v) => v != null);
    const t4 = at("Q4_K_M"), t3 = at("Q3_K_M");
    const e4 = F.embeddings.map((m) => m.w4).filter((v) => v != null);
    const a4 = F.asr.map((m) => m.w4).filter((v) => v != null);
    const tiles = [];
    if (t4.length) tiles.push([pct(median(t4)), `Chat models at 4 bits (Q4_K_M): typical share of the 16-bit model's task score kept (${t4.length} models${spread(t4)})`]);
    if (t3.length) tiles.push([pct(median(t3)), `The same models at 3 bits (Q3_K_M): the loss becomes visible (${t3.length} models${spread(t3)})`]);
    if (e4.length) tiles.push([pct(median(e4)), `Search (embedding) models at 4 bits: typical search quality kept; ${e4.filter((v) => v >= 95).length} of ${e4.length} keep 95% or more, lowest ${pct(Math.min(...e4))}`]);
    if (a4.length) { const m = median(a4); tiles.push([`${m >= 0 ? "+" : ""}${m.toFixed(2)}`, `Speech recognition at 4 bits: typical change in word error rate, in percentage points (${a4.length} models)`]); }
    $("g-quant-tiles").innerHTML = tiles.map(([n, l]) => `<div class="tile"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");
    $("g-quant-note").textContent = "All MEASURED by the atlas. Chat: llama.cpp files against the 16-bit original on three tasks; models whose only reference was an 8-bit file are left out. " +
      "Search and speech: simulated 4-bit weights against the full-precision model. Values above 100% are measurement noise, not a gain.";
  }

  function pareto() {
    const n = P.metrics.reduce((x, m) => x + m.n, 0), d = P.metrics.reduce((x, m) => x + m.dominated, 0);
    if (n) $("g-dominated").textContent = `${pct((100 * d) / n)} of scored models (${d} of ${n}, over ${P.metrics.length} benchmarks)`;
  }

  function examples() {
    const out = EXAMPLES.map((x) => {
      const t = tierById[x.tier];
      if (!t) return "";
      const kit = K.kits[`${x.tier}|${x.lic}`];
      const picks = kit?.routes?.[x.task] || [];
      const link = `index.html#q=${encodeURIComponent(x.tier)},${encodeURIComponent(x.task)},${x.lic}`;
      const head = `<h3>${esc(subName[x.task] || x.task)} · ${esc(t.name)}</h3><p class="q">“${esc(x.q)}”</p>`;
      const licNeed = x.lic === "commercial" ? "commercially usable (license tier A or B)" : "any license";
      if (!picks.length) return `<article class="g-ex">${head}<p class="ans">No scored model fits yet.</p>
        <p class="why">Nothing in the atlas has a score for this task, fits this device and has ${esc(licNeed)}.</p>
        <p class="open"><a href="${link}">Open in the model finder</a></p></article>`;
      const b = picks[0], name = b.m.split("/").pop();
      const file = isFull(b.q) ? "full-size file" : `${b.q} file`;
      const alt = picks[1] ? ` Runner-up: ${esc(picks[1].m.split("/").pop())} at ${esc(pct(picks[1].s))}.` : "";
      return `<article class="g-ex">${head}
        <p class="ans"><a href="https://huggingface.co/${esc(b.m)}" target="_blank" rel="noopener">${esc(name)}</a> <span class="muted small">(${esc(file)})</span></p>
        <dl><dt>Score</dt><dd>${esc(pct(b.s))} of the best open model ${ev(b.ev)}</dd>
          <dt>Memory</dt><dd>${esc(gb(b.mem))} of ${esc(String(mem(t)))} GB</dd>
          <dt>Speed</dt><dd>${speed(b.sp)}</dd>
          <dt>License</dt><dd>${LIC ? LIC.badge(b.lic) : esc(b.lic)}</dd></dl>
        <p class="why">Steps: ${esc(t.name)} → ${esc(subName[x.task] || x.task)} → ${esc(licNeed)} → the highest score among files of 4 bits or more that fit.${alt}</p>
        <p class="open"><a href="${link}">See all picks in the model finder</a></p></article>`;
    });
    $("g-examples").innerHTML = out.join("");
  }

  async function init() {
    const get = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(`${u} ${r.status}`); return r.json(); });
    [META, K, F, P] = await Promise.all(["data/meta.json", "data/kits.json", "data/family.json", "data/pareto.json"].map(get));
    window.ATLAS_LABELS.apply(META);
    for (const t of META.tiers) tierById[t.id] = t;
    devices(); tasks(); licenses(); quant(); pareto(); examples();
    $("g-status").textContent = `Numbers on this page are read from the atlas snapshot of ${K.atlas_snapshot} and update with it.`;
    $("snapshot").textContent = `Atlas snapshot ${K.atlas_snapshot}.`;
    if (window.ATLAS_CONFIG?.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(window.ATLAS_CONFIG.repoUrl)}">Source code</a>.`);
  }
  init().catch((e) => { $("g-status").innerHTML = `<span class="error">Could not load the atlas data: ${esc(e.message)}</span>`; });
})();
