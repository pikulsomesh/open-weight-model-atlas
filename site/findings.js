// Findings page. Section "How fast does the edge catch up?" reads data/catchup.json
// (tools/build_findings.py, which runs paper/analyses.py on the atlas). No numbers are written here.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const NS = "http://www.w3.org/2000/svg";
  const t = (d) => new Date(d + "T00:00:00Z").getTime();
  const fmtV = (v) => (Math.abs(v) >= 100 ? Math.round(v) : v.toFixed(1));
  const mult = (x) => (x == null ? null : x >= 10 ? Math.round(x) : x.toFixed(1));
  const short = (m) => m.split("/").pop();

  function lagCell(m, minRisk) {
    if (!m.steps_by_larger) return '<span class="muted">every step set by an edge model</span>';
    if (m.km_median_months == null) return `not reached <span class="muted">(${m.steps_by_larger - m.matched} open)</span>`;
    const weak = m.km_at_risk != null && m.km_at_risk < minRisk;
    return `${m.km_median_months} months <span class="muted">(${m.km_at_risk} at risk)</span>${weak ? '<sup title="Fewer steps at risk than the reporting threshold: not well determined">*</sup>' : ""}`;
  }

  function tiles(d) {
    const M = d.metrics.filter((m) => m.steps_by_larger > 0);
    const firm = M.filter((m) => m.km_median_months != null && m.km_at_risk >= d.min_at_risk);
    const meds = firm.map((m) => m.km_median_months).sort((a, b) => a - b);
    const open = M.reduce((a, m) => a + m.steps_by_larger - m.matched, 0);
    const allSteps = M.reduce((a, m) => a + m.steps_by_larger, 0);
    const edgeOnly = d.metrics.filter((m) => m.steps && !m.steps_by_larger).map((m) => m.label);
    const yr = d.metrics.find((m) => m.id === "lmarena_text" && m.year_as_params) || d.metrics.find((m) => m.year_as_params);
    const T = [];
    if (meds.length) T.push([meds.length > 1 ? `${meds[0]}–${meds[meds.length - 1]} months` : `${meds[0]} months`,
      `median wait for an edge model to match a larger model's best score, on the ${meds.length} benchmarks with enough steps (${firm.map((m) => m.label).join(", ")})`]);
    T.push([`${allSteps - open} of ${allSteps}`, `new best scores set by larger models that an edge model has since matched, over ${M.length} benchmarks`]);
    if (yr) T.push([`${mult(yr.year_as_params)}×`, `one year newer is worth about this many times the parameters on ${yr.label}` +
      (yr.year_as_params_ci ? ` (95% CI ${mult(yr.year_as_params_ci[0])}–${mult(yr.year_as_params_ci[1])}×)` : "")]);
    if (edgeOnly.length) T.push([edgeOnly.join(", "), "every new best score was set by a model that already fits the edge tier"]);
    $("cu-tiles").innerHTML = T.map(([n, l]) => `<div class="tile"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");
  }

  function table(d) {
    const rows = d.metrics.map((m) => `<tr>
      <th scope="row">${esc(m.label)}</th>
      <td class="num">${m.steps} <span class="muted">(${m.steps_by_edge} by edge)</span></td>
      <td class="num">${m.steps_by_larger ? `${m.matched} of ${m.steps_by_larger}` : "–"}</td>
      <td>${lagCell(m, d.min_at_risk)}</td>
      <td class="num">${m.km_within_12 != null ? m.km_within_12 + "%" : "–"}</td>
      <td class="num">${m.le4b_steps ? (m.le4b_km_median_months != null ? m.le4b_km_median_months + " mo" : "not reached") : "–"}</td>
      <td class="num">${m.year_as_params ? `${mult(m.year_as_params)}×${m.year_as_params_ci ? ` <span class="muted">(${mult(m.year_as_params_ci[0])}–${mult(m.year_as_params_ci[1])})</span>` : ""}` : '<span class="muted">–</span>'}</td>
      <td>${esc(m.data_end.slice(0, 7))}</td></tr>`).join("");
    $("cu-table").innerHTML = `<thead><tr><th>Benchmark</th><th>New best scores</th><th>Matched by edge</th>
      <th>Median wait (Kaplan–Meier)</th><th>Matched within 12 months</th><th>Median wait, models ≤ 4B</th>
      <th>1 year newer ≈ parameters ×</th><th>Data to</th></tr></thead><tbody>${rows}</tbody>`;
    $("cu-table-note").innerHTML = `“At risk” is the number of steps still waiting at the median; * marks fewer than ${d.min_at_risk}, so the median is not well determined.
      The last column is a regression of score on log parameters and release date, shown only where the size effect is clear; the interval is a bootstrap over model families.`;
  }

  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
    if (parent) parent.appendChild(e);
    return e;
  }

  function chart(m) {
    const W = 340, H = 210, P = { l: 44, r: 10, t: 8, b: 26 };
    const pts = m.points;
    const x0 = t(pts[0][0]), x1 = t(m.data_end);
    const vals = pts.map((p) => p[1]);
    let y0 = Math.min(...vals), y1 = Math.max(...vals);
    const pad = (y1 - y0) * 0.06 || 1; y0 = y0 >= 0 ? Math.max(0, y0 - pad) : y0 - pad; y1 += pad;
    // "nice" ticks: step of 1, 2 or 5 x 10^k, about four ticks
    const raw = (y1 - y0) / 4, k = 10 ** Math.floor(Math.log10(raw));
    const step = [0.1, 0.2, 0.5, 1, 2, 5, 10].map((f) => f * k).find((v) => (y1 - y0) / v <= 5);
    const ticks = []; for (let v = Math.ceil(y0 / step) * step; v <= y1 + 1e-9; v += step) ticks.push(v);
    const X = (d) => P.l + ((t(d) - x0) / Math.max(1, x1 - x0)) * (W - P.l - P.r);
    const Y = (v) => H - P.b - ((v - y0) / (y1 - y0)) * (H - P.t - P.b);
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": `${m.label}: best open score over time, all models and edge models` });
    const g = el("g", { class: "grid" }, svg);
    for (const v of ticks) {
      el("line", { x1: P.l, x2: W - P.r, y1: Y(v), y2: Y(v) }, g);
      el("text", { x: P.l - 4, y: Y(v) + 3, "text-anchor": "end", class: "tick" }, g).textContent = +v.toFixed(6);
    }
    const ya = new Date(x0).getUTCFullYear(), yb = new Date(x1).getUTCFullYear();
    const every = yb - ya > 4 ? 2 : 1;
    for (let y = ya + 1; y <= yb; y += every) {
      const d = `${y}-01-01`;
      el("line", { x1: X(d), x2: X(d), y1: P.t, y2: H - P.b, class: "vgrid" }, g);
      el("text", { x: X(d), y: H - P.b + 14, "text-anchor": "middle", class: "tick" }, g).textContent = y;
    }
    el("text", { x: 10, y: P.t + (H - P.t - P.b) / 2, class: "axis", transform: `rotate(-90 10 ${P.t + (H - P.t - P.b) / 2})`, "text-anchor": "middle" }, svg).textContent = m.unit;
    for (const p of pts) {
      const [d, v, id, edge, pb] = p;
      const s = edge ? el("circle", { cx: X(d), cy: Y(v), r: 2.6, class: "pt pt-edge" }, svg)
        : el("rect", { x: X(d) - 2.3, y: Y(v) - 2.3, width: 4.6, height: 4.6, class: "pt pt-all" }, svg);
      el("title", {}, s).textContent = `${short(id)} (${pb ? pb + "B, " : ""}${edge ? "edge" : "larger"}): ${fmtV(v)} ${m.unit}, released ${d}`;
    }
    for (const [key, cls] of [["frontier_all", "fr-all"], ["frontier_edge", "fr-edge"]]) {
      const f = m[key];
      if (!f.length) continue;
      let dd = `M${X(f[0][0])},${Y(f[0][1])}`;
      for (let i = 1; i < f.length; i++) dd += `H${X(f[i][0])}V${Y(f[i][1])}`;
      dd += `H${X(m.data_end)}`;
      el("path", { d: dd, class: `fr ${cls}` }, svg);
    }
    const sub = !m.steps_by_larger ? "all new bests set by edge models"
      : `${m.matched} of ${m.steps_by_larger} matched · median ${m.km_median_months != null ? m.km_median_months + " months" : "not reached"}`;
    const steps = m.step_log.map((s) => `<tr><td>${esc(s.date)}</td><td>${esc(short(s.model))}</td><td class="num">${fmtV(s.value)}</td>
      <td>${s.matched ? `matched after ${s.months} months` : `open for ${s.months} months`}</td></tr>`).join("");
    const fig = document.createElement("figure");
    fig.className = "cu-chart";
    fig.innerHTML = `<figcaption><strong>${esc(m.label)}</strong> <span class="small muted">${esc(sub)}</span></figcaption>`;
    fig.appendChild(svg);
    fig.insertAdjacentHTML("beforeend", `<details class="small"><summary>Table: steps set by larger models</summary>${steps
      ? `<div class="table-wrap"><table><thead><tr><th>Released</th><th>Model</th><th>Score</th><th>Edge model</th></tr></thead><tbody>${steps}</tbody></table></div>`
      : "<p>None.</p>"}</details>`);
    return fig;
  }

  async function init() {
    const d = await fetch("data/catchup.json").then((r) => { if (!r.ok) throw new Error("data/catchup.json " + r.status); return r.json(); });
    $("cu-status").textContent = `Computed from the atlas snapshot of ${d.atlas_snapshot}. The paper's numbers come from a frozen snapshot and can differ slightly.`;
    $("snapshot").textContent = `Atlas snapshot ${d.atlas_snapshot}.`;
    tiles(d);
    table(d);
    const order = [...d.metrics].sort((a, b) => (b.steps_by_larger > 0) - (a.steps_by_larger > 0) || b.n_models - a.n_models);
    const box = $("cu-charts");
    for (const m of order) if (m.points.length) box.appendChild(chart(m));
    $("cu-method").innerHTML = [
      d.method,
      `Edge model: ${d.edge_definition}. The "models ≤ 4B" column repeats the analysis with a 4B-parameter cutoff instead.`,
      "A short wait can mean the edge caught up fast, or that the larger model was released late on the Hub. Few steps per benchmark make the medians rough; the at-risk count says how rough.",
    ].map((s) => `<li>${esc(s)}</li>`).join("");
  }
  init().catch((e) => { $("cu-status").innerHTML = `<span class="error">Could not load the catch-up data: ${esc(e.message)}</span>`; });
})();
