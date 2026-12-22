// 24 GB and 32 GB machines. Reads data/larger.json (tools/larger_machines.py) and the task
// names in data/meta.json. Separate from the 16 GB atlas: no count or pick there uses this.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const LIC = window.ATLAS_LIC;
  const HF = "https://huggingface.co/";
  const PAGE = 25;
  const st = { d: null, tier: "pc_32g", task: "text.chat", lic: "any", need: false, limit: PAGE };
  const getJson = async (u) => { const r = await fetch(u); if (!r.ok) throw new Error(u + " " + r.status); return r.json(); };
  const size = (n) => (!n ? "size unknown" : n >= 1e9 ? `${+(n / 1e9).toFixed(n >= 1e10 ? 0 : 1)}B parameters` : `${Math.round(n / 1e6)}M parameters`);
  const EV = { PUBLISHED: "Published by others", MEASURED: "Measured by this project", PREDICTED: "Calculated by this project" };
  const ev = (l) => (EV[l] ? `<span class="ev ${l.toLowerCase()}" title="${EV[l]}">${l}</span>` : "");
  // Every model here is in the atlas, so its name opens its own page.
  const page = (id) => `model.html?id=${encodeURIComponent(id).replace(/%2F/g, "/")}`;
  const short = (id) => id.split("/").pop();

  // One model on the chosen machine: its file, and what its score refers to.
  function view(row) {
    const m = st.d.models[row.model_id], f = m?.fit[st.tier];
    if (!f) return null;
    const v = m.versions[f[0]], own = row.version_score?.[st.tier];
    const score = own ? own[0] : row.score ?? null;
    return { id: row.model_id, m, v, tight: f[1] === "tight", score, ev: own ? own[1] : row.evidence,
      status: score == null ? "" : v.orig || own ? "" : st.d.status_text.full_size_only };
  }
  const rows = () => {
    const tiers = LIC.USE_PRESETS.find((u) => u.id === st.lic).tiers;
    return (st.d.tasks[st.task] || []).map(view)
      .filter((x) => x && tiers.includes(x.m.license) && !(st.need && x.m.fits_16gb))
      .sort((a, b) => (b.score ?? -1) - (a.score ?? -1));
  };
  const fileText = (x) => `${x.v.orig ? "Original file" : esc(x.v.label) + " file"}${x.v.gb ? `, ${+x.v.gb.toFixed(1)} GB` : ""}`;
  const fileUrl = (x) => HF + x.v.repo + (x.v.file ? "/blob/main/" + x.v.file.split("/").map(encodeURIComponent).join("/") : "");
  const needText = (x) => `${+x.v.need.toFixed(1)} GB${x.tight ? " (tight: close other apps)" : ""}`;
  const scoreText = (x) => (x.score == null ? '<span class="muted">No score yet</span>'
    : `<strong>${x.score}</strong> of 100 ${ev(x.ev)}${x.status ? `<span class="x-status">${esc(x.status)}</span>` : ""}`);

  function card(x, i) {
    return `<li class="pick"><div class="pick-head"><span class="pick-rank">${i + 1}</span>
        <div><a class="pick-name" href="${esc(page(x.id))}">${esc(short(x.id))}</a>
        <div class="small muted">${esc(x.id.split("/")[0])} · ${size(x.m.params)}</div></div></div>
      <dl class="pick-facts"><dt>Score</dt><dd>${scoreText(x)}</dd><dt>File</dt><dd>${fileText(x)}</dd>
        <dt>Memory</dt><dd>${needText(x)}</dd><dt>License</dt><dd>${LIC.badge(x.m.license)}</dd></dl>
      <div class="pick-actions"><a href="${esc(fileUrl(x))}" target="_blank" rel="noopener">Get the file</a>${x.m.gated ? '<span class="small muted">Accept the terms on Hugging Face first</span>' : ""}</div></li>`;
  }
  function draw() {
    const p = new URLSearchParams({ hw: st.tier, task: st.task });
    if (st.lic !== "any") p.set("lic", st.lic);
    if (st.need) p.set("need", "1");
    history.replaceState(null, "", "#" + p);
    const all = rows(), scored = all.filter((x) => x.score != null), tier = st.d.tiers.find((t) => t.id === st.tier);
    const big = all.filter((x) => !x.m.fits_16gb).length;
    if (!all.length) { $("results").innerHTML = '<p>No model in the atlas matches these choices. Try another license choice or task.</p>'; return; }
    const shown = all.slice(0, st.limit);
    $("results").innerHTML = `
      <p class="small muted">${esc(tier.examples)}. We count on ${+tier.usable_gb.toFixed(1)} GB of it for the model.</p>
      <h2>Top picks</h2>
      ${scored.length ? `<ol class="picks">${scored.slice(0, 3).map(card).join("")}</ol>` : "<p>None of the models that fit has a score for this task, so there is no pick. They are listed below.</p>"}
      <h2>All ${all.length} model${all.length === 1 ? "" : "s"} that fit</h2>
      <p class="small muted">${scored.length} with a score; ${big} need${big === 1 ? "s" : ""} more than a 16 GB PC. Small models without a score are left out here; they are on <a href="index.html#task=${encodeURIComponent(st.task)}">Find a model</a>.</p>
      <div class="table-wrap"><table class="x-list"><thead><tr><th>Model</th><th>Score</th><th class="x-wide">File</th><th class="num">Memory</th><th>License</th></tr></thead><tbody>
      ${shown.map((x) => `<tr><td><a href="${esc(page(x.id))}">${esc(short(x.id))}</a><div class="small muted">${esc(x.id.split("/")[0])} · ${size(x.m.params)}</div></td>
        <td>${scoreText(x)}</td><td class="x-wide"><a href="${esc(fileUrl(x))}" target="_blank" rel="noopener">${fileText(x)}</a></td><td class="num">${+x.v.need.toFixed(1)} GB${x.tight ? "<br><span class=\"small muted\">tight</span>" : ""}</td><td>${LIC.badge(x.m.license)}</td></tr>`).join("")}
      </tbody></table></div>
      ${all.length > shown.length ? `<button type="button" id="more" class="x-more">Show more (${all.length - shown.length} left)</button>` : ""}`;
    if ($("more")) $("more").onclick = () => { st.limit += PAGE; draw(); };
  }
  function readHash() {
    const p = new URLSearchParams(location.hash.slice(1)), d = st.d;
    if (d.tiers.some((t) => t.id === p.get("hw"))) st.tier = p.get("hw");
    if (d.tasks[p.get("task")]) st.task = p.get("task");
    if (LIC.USE_PRESETS.some((u) => u.id === p.get("lic"))) st.lic = p.get("lic");
    st.need = p.get("need") === "1";
  }
  function sync() { $("tier").value = st.tier; $("task").value = st.task; $("lic").value = st.lic; $("need").checked = st.need; }
  async function init() {
    const [d, meta] = await Promise.all([getJson("data/larger.json"), getJson("data/meta.json")]);
    window.ATLAS_LABELS?.apply(meta);
    st.d = d;
    $("tier").innerHTML = d.tiers.map((t) => `<option value="${t.id}">${esc(t.name)}</option>`).join("");
    $("task").innerHTML = meta.areas.map((a) => {
      const s = a.sub_areas.filter((x) => d.tasks[x.id]?.length);
      return s.length ? `<optgroup label="${esc(a.name)}">${s.map((x) => `<option value="${x.id}">${esc(x.name)}</option>`).join("")}</optgroup>` : "";
    }).join("");
    $("lic").innerHTML = LIC.USE_PRESETS.map((u) => `<option value="${u.id}">${esc(u.label)}</option>`).join("");
    readHash(); sync();
    $("controls").hidden = false;
    $("controls").onsubmit = (e) => e.preventDefault();
    $("controls").onchange = () => {
      Object.assign(st, { tier: $("tier").value, task: $("task").value, lic: $("lic").value, need: $("need").checked, limit: PAGE });
      draw();
    };
    window.addEventListener("hashchange", () => { readHash(); sync(); draw(); });
    $("snapshot").textContent = `Data built ${String(d.atlas_generated_at).slice(0, 10)}.`;
    draw();
  }
  init().catch(() => { $("results").innerHTML = '<p class="error">The list could not be loaded. Reload the page to try again.</p>'; });
})();
