// Extra tasks. Reads data/extra_tasks.json (tools/extra_tasks.py). Separate from the atlas's own
// 24 tasks: no count or pick there uses this. Scores of different tables are never mixed.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const LIC = window.ATLAS_LIC;
  const HF = "https://huggingface.co/";
  const PAGE = 15;
  const st = { d: null, task: null, lic: "any", fit: false, limit: {} };
  const FIT = { yes: "Fits", compressed: "Fits if compressed to 4 bits", no: "Too big" };
  const size = (n) => (!n ? "size unknown" : n >= 1e9 ? `${+(n / 1e9).toFixed(n >= 1e10 ? 0 : 1)}B parameters` : `${+(n / 1e6).toFixed(n >= 1e7 ? 0 : 1)}M parameters`);
  const file = (gb) => (gb == null ? "Size unknown" : gb >= 1 ? `${+gb.toFixed(1)} GB` : `${Math.max(1, Math.round(gb * 1000))} MB`);
  const short = (id) => id.split("/").pop();
  const link = (id, cls) => `<a${cls ? ` class="${cls}"` : ""} href="${esc(HF + id)}" target="_blank" rel="noopener">${esc(short(id))}</a>`;

  const rowsOf = (tb) => {
    const tiers = LIC.USE_PRESETS.find((u) => u.id === st.lic).tiers;
    return tb.rows.map((r) => ({ id: r.model_id, score: r.score, m: st.d.models[r.model_id] }))
      .filter((x) => tiers.includes(x.m.license) && (!st.fit || ["yes", "compressed"].includes(x.m.fits_16gb)));
  };
  const score = (tb, x) => `<strong>${x.score.toFixed(tb.digits)}</strong>${tb.unit.startsWith("%") ? "%" : ""}`;
  const badge = (m) => LIC.badge(m.license, m.license_note);

  function card(tb, x, i) {
    return `<li class="pick"><div class="pick-head"><span class="pick-rank">${i + 1}</span>
        <div>${link(x.id, "pick-name")}<div class="small muted">${esc(x.id.split("/")[0])} · ${size(x.m.params)}</div></div></div>
      <dl class="pick-facts"><dt>Score</dt><dd>${score(tb, x)} <span class="small muted">${esc(tb.unit.replace(/^% /, ""))}</span></dd>
        <dt>File</dt><dd>${file(x.m.gb)}</dd><dt>16 GB PC</dt><dd>${FIT[x.m.fits_16gb] || "Not known"}</dd>
        <dt>License</dt><dd>${badge(x.m)}</dd></dl>
      ${x.m.gated ? '<div class="pick-actions"><span class="small muted">Accept the terms on Hugging Face first</span></div>' : ""}</li>`;
  }
  function table(tb, i) {
    const rows = rowsOf(tb), n = st.limit[tb.id] || PAGE, shown = rows.slice(0, n);
    const head = `<h2>${esc(tb.title)}</h2><p>${esc(tb.explain)}</p>
      <p class="small muted">Tests run by: ${esc(tb.run_by)} <a href="${esc(tb.url)}" target="_blank" rel="noopener">Source</a>${tb.where ? ` (${esc(tb.where)})` : ""}, ${esc(tb.as_of)}.</p>`;
    if (!rows.length) return `<section class="x-task">${head}<p>No model in this table matches your choices.</p></section>`;
    return `<section class="x-task">${head}
      ${i === 0 ? `<h3>Top picks</h3><ol class="picks">${rows.slice(0, 3).map((x, k) => card(tb, x, k)).join("")}</ol>${rows.length > 3 ? `<h3>All ${rows.length} scored models</h3>` : ""}` : ""}
      ${i === 0 && rows.length <= 3 ? "" : `<div class="table-wrap"><table class="x-list"><thead><tr><th>Model</th><th class="num">${esc(tb.unit.startsWith("%") ? tb.unit : tb.higher_is_better ? "Points" : "Error")}</th><th class="num">File</th><th class="x-wide">16 GB PC</th><th>License</th></tr></thead><tbody>
      ${shown.map((x) => `<tr><td>${link(x.id)}<div class="small muted">${esc(x.id.split("/")[0])} · ${size(x.m.params)}</div></td><td class="num">${score(tb, x)}</td>
        <td class="num">${file(x.m.gb)}</td><td class="x-wide">${FIT[x.m.fits_16gb] || "Not known"}</td><td>${badge(x.m)}</td></tr>`).join("")}
      </tbody></table></div>`}
      ${rows.length > n ? `<button type="button" class="x-more" data-more="${esc(tb.id)}">Show more (${rows.length - n} left)</button>` : ""}</section>`;
  }
  function draw() {
    const t = st.d.tasks.find((x) => x.id === st.task), p = new URLSearchParams({ task: st.task });
    if (st.lic !== "any") p.set("lic", st.lic);
    if (st.fit) p.set("fit", "1");
    history.replaceState(null, "", "#" + p);
    $("results").innerHTML = `<p><strong>${esc(t.name)}.</strong> ${esc(t.plain)}</p>${t.tables.map(table).join("")}
      <p class="small muted">We found ${t.counts.open_models} well-used open models for this task on Hugging Face; ${t.counts.scored} of them have a score here.</p>`;
  }
  function readHash() {
    const p = new URLSearchParams(location.hash.slice(1)), d = st.d;
    st.task = d.tasks.some((t) => t.id === p.get("task")) ? p.get("task") : st.task || d.tasks[0].id;
    st.lic = LIC.USE_PRESETS.some((u) => u.id === p.get("lic")) ? p.get("lic") : "any";
    st.fit = p.get("fit") === "1";
    $("task").value = st.task; $("lic").value = st.lic; $("fit").checked = st.fit;
  }
  async function init() {
    const r = await fetch("data/extra_tasks.json");
    if (!r.ok) throw new Error("extra_tasks.json " + r.status);
    const d = st.d = await r.json(), b = d.bar;
    $("task").innerHTML = d.tasks.map((t) => `<option value="${esc(t.id)}">${esc(t.name)}</option>`).join("");
    $("lic").innerHTML = LIC.USE_PRESETS.map((u) => `<option value="${u.id}">${esc(u.label)}</option>`).join("");
    $("how").innerHTML = `
      <li><strong>Which tasks:</strong> a task is here only if Hugging Face has at least ${b.min_open_models} open models for it with ${b.min_downloads} or more downloads a month and ${b.min_likes} or more likes, and at least ${b.min_scored} of them have a score in a table we can point to.</li>
      <li><strong>Scores</strong> are copied from the linked source. We have not repeated the tests. Each table uses its own tests, so a score in one table can't be compared with a score in another.</li>
      <li><strong>Missing models:</strong> a good model may be missing because nobody listed it in these tables.</li>
      <li><strong>"Fits"</strong> is calculated from the file size, not tested. We count on ${d.usable_gb_16} GB of a 16 GB PC for the model. "Compressed to 4 bits" means a smaller copy of the model; nobody we know of has measured how much these scores drop after that.</li>
      <li>These tasks are counted apart from the atlas's own totals.</li>`;
    readHash();
    $("controls").hidden = false;
    $("controls").onsubmit = (e) => e.preventDefault();
    $("controls").onchange = () => { Object.assign(st, { task: $("task").value, lic: $("lic").value, fit: $("fit").checked, limit: {} }); draw(); };
    $("results").onclick = (e) => { const id = e.target.dataset?.more; if (id) { st.limit[id] = (st.limit[id] || PAGE) + PAGE; draw(); } };
    window.addEventListener("hashchange", () => { readHash(); draw(); });
    $("snapshot").textContent = `Model pages read ${d.hub_accessed}.`;
    draw();
  }
  init().catch(() => { $("results").innerHTML = '<p class="error">The list could not be loaded. Reload the page to try again.</p>'; });
})();
