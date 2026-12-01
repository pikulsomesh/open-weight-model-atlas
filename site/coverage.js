// Coverage chart for the About page: overlaid histograms of model counts by
// parameter size, one per modality (area), log-spaced bins, edge bound marked
// (meta.edge.max_params, from taxonomy.yaml).
// Reads data/atlas.json (or the fictitious sample) and data/meta.json.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let EDGE = 4e9, LADDER = null, byFit = false;
  // Bin edges (parameters): half-decade steps from 10M to 1T.
  const EDGES = [1e7, 3e7, 1e8, 3e8, 1e9, 3e9, 1e10, 3e10, 1e11, 3e11, 1e12];
  // Second channel for the categorical colours: one dash pattern per series.
  const DASH = ["", "7 3", "2 2", "9 3 2 3", "4 4", "1 3", "12 4", "3 6"];
  const fmt = (n) => (n >= 1e12 ? n / 1e12 + "T" : n >= 1e9 ? n / 1e9 + "B" : n / 1e6 + "M");
  const root = document.getElementById("coverage");
  if (!root) return;

  async function getJson(u) { const r = await fetch(u); if (!r.ok) throw new Error(u); return r.json(); }

  async function init() {
    const meta = await getJson("data/meta.json");
    if (meta.edge?.max_params) EDGE = meta.edge.max_params;
    LADDER = meta.edge?.full_ladder_max_params || null; // every quant level kept up to here
    byFit = !!meta.edge?.fit_tiers?.length;
    document.querySelectorAll(".edge-max").forEach((e) => (e.textContent = byFit ? "about 9B parameters at 4-bit" : fmt(EDGE) + " parameters"));
    let atlas, sample = false;
    const models = new Map(); // one entry per model, not per quantized variant
    try {
      const idx = await getJson("data/atlas/index.json");
      for (const [model_id, area, params_total, role] of idx.models) if (params_total) models.set(model_id, { model_id, area, params_total, role });
    } catch {
      try { atlas = await getJson("data/atlas.json"); } catch { atlas = await getJson("data/sample_atlas.json"); sample = true; }
      for (const r of atlas.records) if (r.params_total && !models.has(r.model_id)) models.set(r.model_id, r);
    }
    const areaOrder = meta.areas.map((a) => a.id);
    const areaName = Object.fromEntries(meta.areas.map((a) => [a.id, a.name]));
    const present = areaOrder.filter((a) => [...models.values()].some((r) => r.area === a));
    const series = present.map((a, i) => ({ id: a, name: areaName[a], slot: i + 1, on: true,
      counts: EDGES.slice(0, -1).map((lo, b) => [...models.values()].filter((r) => r.area === a && r.params_total >= lo && (r.params_total < EDGES[b + 1] || (b === EDGES.length - 2 && r.params_total >= EDGES[b + 1]))).length) }));
    const total = models.size;
    const edgeCount = [...models.values()].filter((r) => (r.role ? r.role === "edge" : r.params_total <= EDGE)).length;
    // Evidence breakdown of the edge set, from docs/reports/coverage.json (copied in the pages build).
    let evLine = "";
    try {
      const ev = (await getJson("data/coverage.json")).edge_models_by_evidence || {};
      const n = (k) => (ev[k] ?? 0).toLocaleString("en-US");
      if (ev.cataloged) evLine = `<p class="small">Edge set by evidence: ${n("cataloged")} cataloged, ${n("quality_PUBLISHED")} with a PUBLISHED quality score${ev.quality_MEASURED ? `, ${n("quality_MEASURED")} with a MEASURED quality score` : ""}, ${n("speed_MEASURED")} with MEASURED speed and ${n("speed_ESTIMATED")} with ESTIMATED speed.</p>`;
    } catch { /* optional */ }
    root.innerHTML = evLine + `
      <p class="small">${total} models${sample ? " (fictitious sample data until the first snapshot)" : ""}, ${edgeCount} of them in the edge set${byFit ? " (runs on a 4-core CPU with 16 GB of RAM)" : ` (at or under ${fmt(EDGE)} parameters)`}.
        Each outline is one modality; overlaps show where modalities share a size range. Click a legend entry to hide or show it.</p>
      <div class="viz-legend" role="group" aria-label="Modalities">${series.map((s) => `<button type="button" aria-pressed="true" data-s="${s.id}"><svg width="22" height="10" aria-hidden="true"><line x1="1" y1="5" x2="21" y2="5" style="stroke:var(--series-${s.slot})" stroke-width="2.5" stroke-dasharray="${DASH[s.slot - 1]}"/></svg>${esc(s.name)}</button>`).join("")}</div>
      <div class="viz-wrap"><svg role="img" aria-label="Histogram of model counts by parameter size, per modality"></svg><div class="viz-tip" hidden></div></div>
      <details><summary class="small">Table view</summary><div class="table-wrap"><table class="small" id="coverage-table"></table></div></details>`;
    root.querySelector(".viz-legend").onclick = (e) => {
      const b = e.target.closest("button"); if (!b) return;
      const s = series.find((x) => x.id === b.dataset.s); s.on = !s.on; b.setAttribute("aria-pressed", s.on); draw();
    };
    document.getElementById("coverage-table").innerHTML =
      `<thead><tr><th>Parameters</th>${series.map((s) => `<th>${esc(s.name)}</th>`).join("")}</tr></thead><tbody>` +
      EDGES.slice(0, -1).map((lo, b) => `<tr><td>${fmt(lo)}–${fmt(EDGES[b + 1])}</td>${series.map((s) => `<td>${s.counts[b]}</td>`).join("")}</tr>`).join("") + "</tbody>";
    const draw = () => render(series);
    draw();
    window.addEventListener("resize", draw);
  }

  function render(series) {
    const svg = root.querySelector(".viz-wrap svg");
    const tip = root.querySelector(".viz-tip");
    const W = Math.max(300, root.clientWidth), H = 280, m = { l: 46, r: 18, t: 22, b: 36 };
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`); svg.setAttribute("width", W); svg.setAttribute("height", H);
    const nb = EDGES.length - 1;
    const x = (i) => m.l + (i / nb) * (W - m.l - m.r);
    const lx = (v) => x((Math.log10(v) - 7) / 0.5);
    const on = series.filter((s) => s.on);
    const ymax = Math.max(1, ...on.flatMap((s) => s.counts));
    const step = ymax <= 5 ? 1 : ymax <= 12 ? 2 : Math.ceil(ymax / 5);
    const top = Math.ceil(ymax / step) * step;
    const y = (v) => H - m.b - (v / top) * (H - m.t - m.b);
    let g = "";
    for (let v = 0; v <= top; v += step) g += `<line class="grid" x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}"/><text class="tick" x="${m.l - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`;
    EDGES.forEach((e, i) => { if (i % 2 === 0 || W > 520) g += `<text class="tick" x="${x(i)}" y="${H - m.b + 16}" text-anchor="middle">${fmt(e)}</text>`; });
    g += `<text class="axis" x="${(W + m.l) / 2}" y="${H - 4}" text-anchor="middle">Parameters (log scale)</text>`;
    g += `<text class="axis" transform="translate(11 ${(H - m.b + m.t) / 2}) rotate(-90)" text-anchor="middle">Models</text>`;
    // Edge bound.
    // With a fit-tier definition, max_params is a hard ceiling (variants must fit 16 GB), and
    // full_ladder_max_params is where every quantization level is still kept.
    const lines = byFit ? [[EDGE, `16 GB ceiling, ${fmt(EDGE)}`]].concat(LADDER ? [[LADDER, `all quant levels to ${fmt(LADDER)}`]] : []) : [[EDGE, `edge bound, ${fmt(EDGE)}`]];
    lines.forEach(([x, label], i) => {
      const tx = lx(x);
      // First label to the right of its line, the second to the left, so close lines do not collide.
      const right = i === 0;
      g += `<line class="edge" x1="${tx}" x2="${tx}" y1="${m.t}" y2="${H - m.b}"/><text class="tick" x="${right ? tx + 4 : tx - 4}" y="${m.t - 8}" text-anchor="${right ? "start" : "end"}">${label}</text>`;
    });
    for (const s of on) {
      let d = `M${x(0)},${y(0)}`;
      s.counts.forEach((c, b) => { d += ` L${x(b)},${y(c)} L${x(b + 1)},${y(c)}`; });
      d += ` L${x(nb)},${y(0)} Z`;
      g += `<path d="${d}" style="fill:var(--series-${s.slot});stroke:var(--series-${s.slot})" stroke-dasharray="${DASH[s.slot - 1]}" class="hist"/>`;
    }
    for (let b = 0; b < nb; b++) g += `<rect class="hit" data-b="${b}" x="${x(b)}" y="${m.t}" width="${x(b + 1) - x(b)}" height="${H - m.t - m.b}"/>`;
    g += `<line class="baseline" x1="${m.l}" x2="${W - m.r}" y1="${y(0)}" y2="${y(0)}"/>`;
    svg.innerHTML = g;
    svg.querySelectorAll(".hit").forEach((r) => {
      r.onmouseenter = r.onfocus = () => {
        const b = +r.dataset.b;
        tip.innerHTML = `<strong>${fmt(EDGES[b])}–${fmt(EDGES[b + 1])}</strong>` + on.map((s) => `<div><i style="background:var(--series-${s.slot})"></i>${esc(s.name)}: ${s.counts[b]}</div>`).join("");
        tip.hidden = false;
        const left = Math.min(x(b + 1) + 8, W - 170);
        tip.style.left = left + "px"; tip.style.top = m.t + "px";
        r.classList.add("on");
      };
      r.onmouseleave = r.onblur = () => { tip.hidden = true; r.classList.remove("on"); };
    });
  }

  init().catch((e) => { root.innerHTML = `<p class="error">Could not load coverage data: ${esc(e.message)}</p>`; });
})();
