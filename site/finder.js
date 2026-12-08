// Quick finder on the home page: pick a device, a task and a license need, get the top picks.
// Data: data/kits.json (tools/build_kits.py, same selection rule as the local kit) and
// data/meta.json (devices, task names, edge fit tier). Nothing here is hard-coded per model.
// URL: #q=<tier>,<task>,<lic> is read once on load so a pick can be shared.
(function () {
  "use strict";
  const LIC = window.ATLAS_LIC;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (e) => `<span class="ev ${esc(String(e || "predicted").toLowerCase())}">${esc(String(e || "PREDICTED").toUpperCase())}</span>`;
  const gb = (x) => (x == null ? "?" : x < 1 ? `${Math.round(x * 1024)} MB` : `${x.toFixed(1)} GB`);
  const params = (p) => (!p ? "" : p >= 1 ? `${p.toFixed(p >= 10 ? 0 : 1)}B` : `${Math.round(p * 1000)}M`);
  const UNIT = { gen_tok_s: "tokens/s", pp_tok_s: "prompt tokens/s", rtfx: "× real time", images_s: "images/s",
    pairs_s: "pairs/s", s_per_image: "s per image", s_per_video: "s per video", tok_s: "tokens/s" };
  const num = (v) => (v >= 100 ? Math.round(v) : v >= 10 ? v.toFixed(0) : v >= 1 ? v.toFixed(1) : v.toFixed(2));
  const isFull = (q) => !q || /^(none|bf16|f32|fp16|f16|fp32)$/i.test(q);
  const HASH0 = location.hash; // captured before the atlas view rewrites the hash
  let K, META, subName = {}, tierById = {};

  function speed(sp) {
    if (!sp) return '<span class="muted">not in the atlas yet</span>';
    return `${esc(num(sp.v))} ${esc(UNIT[sp.u] || sp.u || "")}${isFull(sp.q) ? "" : ` <span class="muted">(${esc(sp.q)})</span>`} ${ev(sp.ev)}`;
  }

  // A download far smaller than the memory need means the size record is incomplete: say unknown.
  const dl = (b) => (b.disk && (!b.mem || b.disk >= 0.05 * b.mem) ? `${gb(b.disk)} download` : "download size unknown");

  function card(b, i) {
    const name = b.m.split("/").pop(), org = b.m.split("/")[0];
    const meta = [org, params(b.p), isFull(b.q) ? "" : esc(b.q), b.run === "llama.cpp" ? "GGUF" : ""].filter(Boolean).join(" · ");
    const file = b.file ? `https://huggingface.co/${esc(b.repo)}/blob/main/${esc(b.file)}` : `https://huggingface.co/${esc(b.repo || b.m)}`;
    return `<li class="pick">
      <div class="pick-head"><span class="pick-rank" aria-label="Rank ${i + 1}">${i + 1}</span>
        <div><a class="pick-name" href="https://huggingface.co/${esc(b.m)}" target="_blank" rel="noopener">${esc(name)}</a>
        <div class="small muted">${meta}</div></div></div>
      <dl class="pick-facts">
        <dt>Score</dt><dd><span class="scorebar" aria-hidden="true"><span style="width:${Math.min(100, b.s)}%"></span></span>${esc(b.s)}% of best open ${ev(b.ev)}</dd>
        <dt>Speed</dt><dd>${speed(b.sp)}</dd>
        <dt>Memory</dt><dd>${gb(b.mem)} <span class="muted">· ${dl(b)}</span></dd>
        <dt>License</dt><dd>${LIC ? LIC.badge(b.lic) : esc(b.lic)}</dd>
      </dl>
      <div class="pick-actions"><a href="${file}" target="_blank" rel="noopener">Get the file</a></div>
    </li>`;
  }

  // Smallest device (by memory) that has a pick for this task and license, for the empty state.
  function nearest(task, lic) {
    const mem = (t) => t.vram_gb || t.ram_gb || 0;
    const ok = META.tiers.filter((t) => K.kits[`${t.id}|${lic}`]?.routes?.[task]);
    ok.sort((a, b) => mem(a) - mem(b));
    return ok[0];
  }

  function render() {
    const tier = $("qf-tier").value, task = $("qf-task").value, lic = $("qf-lic").value;
    const t = tierById[tier];
    const picks = K.kits[`${tier}|${lic}`]?.routes?.[task] || [];
    const atlasHash = new URLSearchParams({ task, hw: tier });
    if (lic === "commercial") atlasHash.set("lic", "AB");
    const links = `<p class="qf-links small">
      <a href="#${atlasHash.toString()}" id="qf-compare">Compare every model for this task and device</a> ·
      <a href="kit.html#tier=${encodeURIComponent(tier)}&lic=${encodeURIComponent(lic)}">Best model for every task on this device</a></p>`;
    let body;
    if (picks.length) {
      body = `<p class="small muted qf-note">${esc(t?.representative ? "For example: " + t.representative + "." : "")}
        Ranked by score among models that fit this device at 4 bits or more. Each number carries its evidence level.</p>
        <ol class="picks">${picks.map(card).join("")}</ol>`;
    } else {
      const n = nearest(task, lic);
      body = `<p class="qf-empty">No model in the atlas has a score for ${esc(subName[task] || task)} and fits ${esc(t?.name || tier)}${lic === "commercial" ? " under a commercial-use license" : ""} yet.
        ${n ? `The smallest device with a pick is <button type="button" class="link" data-tier="${esc(n.id)}">${esc(n.name)}</button>.` : ""}</p>`;
    }
    $("qf-out").innerHTML = body + links;
    const nb = $("qf-out").querySelector("button[data-tier]");
    if (nb) nb.onclick = () => { $("qf-tier").value = nb.dataset.tier; render(); };
    $("qf-compare").onclick = () => setTimeout(() => $("shortlist")?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
  }

  async function init() {
    if (!$("quick-finder")) return;
    [K, META] = await Promise.all(["data/kits.json", "data/meta.json"].map((u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); })));
    for (const t of META.tiers) tierById[t.id] = t;
    const subs = new Set(K.sub_areas);
    $("qf-tier").innerHTML = META.tiers.map((t) => `<option value="${esc(t.id)}">${esc(t.name)}</option>`).join("");
    $("qf-task").innerHTML = META.areas.map((a) => {
      const opts = a.sub_areas.filter((s) => subs.has(s.id)).map((s) => { subName[s.id] = s.name; return `<option value="${esc(s.id)}">${esc(s.name)}</option>`; }).join("");
      return opts ? `<optgroup label="${esc(a.name)}">${opts}</optgroup>` : "";
    }).join("");
    const q = (new URLSearchParams(HASH0.slice(1)).get("q") || "").split(",");
    const def = META.edge?.fit_tiers?.[0];
    $("qf-tier").value = tierById[q[0]] ? q[0] : tierById[def] ? def : META.tiers[0].id;
    $("qf-task").value = subs.has(q[1]) ? q[1] : subs.has("text.chat") ? "text.chat" : K.sub_areas[0];
    $("qf-lic").value = q[2] === "any" ? "any" : "commercial";
    for (const id of ["qf-tier", "qf-task", "qf-lic"]) $(id).onchange = render;
    render();
  }
  init().catch((e) => { const o = $("qf-out"); if (o) o.innerHTML = `<p class="error">Could not load the quick finder: ${esc(e.message)}</p>`; });
})();
