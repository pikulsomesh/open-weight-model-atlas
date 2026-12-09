// Measured results page. Plain JS, no build step.
// Reads data/atlas/measured.json (written by tools/split_atlas.py in the pages build). Without it
// (local preview, sample data) the same rows are derived here from data/atlas.json or the sample.
// Only MEASURED numbers are charted, except the optional PREDICTED retention dots, which are
// drawn hollow and labelled.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (l) => (l ? `<span class="ev ${l.toLowerCase()}">${l}</span>` : "");
  // "mean_chance_adjusted(hellaswag,winogrande,arc_challenge)" -> readable text.
  const BENCH = { hellaswag: "HellaSwag", winogrande: "WinoGrande", arc_challenge: "ARC-Challenge", arc_easy: "ARC-Easy", mmlu: "MMLU", piqa: "PIQA" };
  const metricText = (m) => { const x = /^mean_chance_adjusted\((.*)\)$/.exec(m || ""); return x ? "chance-adjusted mean accuracy on " + x[1].split(",").map((b) => BENCH[b] || b).join(", ") : m; };
  const fmtNum = (v) => (v == null ? "" : Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : Math.abs(v) >= 1 ? v.toFixed(2) : v.toPrecision(2));
  const fmtP = (n) => (!n ? "?" : n >= 1e9 ? (n / 1e9).toFixed(1) + "B" : n >= 1e6 ? Math.round(n / 1e6) + "M" : Math.round(n / 1e3) + "K");
  const short = (m) => m.split("/").pop();
  const DASH = ["", "7 3", "2 2", "9 3 2 3", "4 4", "1 3", "12 4", "3 6"];
  const MARK = ["circle", "square", "diamond", "triangle"];
  // Speed metrics in the order shown; "lower" marks metrics where smaller is faster.
  const SPEED = [
    { id: "gen_tok_s", name: "Text generation (tokens/s)", unit: "tok/s" },
    { id: "texts_s", name: "Embeddings (texts/s)", unit: "texts/s" },
    { id: "pairs_s", name: "Reranking (pairs/s)", unit: "pairs/s" },
    { id: "images_s", name: "Vision (images/s)", unit: "images/s" },
    { id: "rtfx", name: "Speech recognition (× real time)", unit: "× real time" },
    { id: "rtf", name: "Speech synthesis (real-time factor, lower is faster)", unit: "RTF", lower: true },
  ];
  let meta = null, D = null, subName = {};

  async function getJson(u) { const r = await fetch(u); if (!r.ok) throw new Error(u + " " + r.status); return r.json(); }
  const rows = (t) => t.rows.map((r) => Object.fromEntries(t.columns.map((c, i) => [c, r[i]])));

  // Same extract as tools/split_atlas.py measured_extract(), for when measured.json is absent.
  function derive(atlas) {
    const speed = [], quality = [], retention = [];
    for (const r of atlas.records) {
      const base = { model_id: r.model_id, variant: r.quant_type || r.id.split("::").pop(), sub_area: r.sub_area, params_total: r.params_total, license_tier: r.license_tier };
      for (const [tier, s] of Object.entries(r.speed || {})) if (s.evidence_level === "MEASURED")
        speed.push({ ...base, tier, metric: s.metric, value: s.value, std: s.std, n_repeats: s.n_repeats, machine_id: s.machine_id, hardware: s.hardware, backend: s.backend });
      for (const s of Object.values(r.raw_scores || {})) if (s.evidence_level === "MEASURED") {
        const ns = r.norm_score?.[r.sub_area];
        quality.push({ ...base, metric: s.metric, value: s.value, unit: s.unit, higher_is_better: s.higher_is_better, norm_score: ns?.evidence_level === "MEASURED" ? ns.value : null, settings: s.settings, as_of: s.as_of });
      }
      const q = r.quality_retained_pct;
      if (q && typeof q === "object" && q.value != null) retention.push({ ...base, bits_per_weight: r.bits_per_weight, retained_pct: q.value, evidence_level: q.evidence_level, vs: q.vs, metric: q.metric });
    }
    return { generated_at: atlas.generated_at, references: (atlas.references || []).filter((x) => x.reference_scope === "measured_edge"), speed, quality, retention };
  }

  async function init() {
    meta = await getJson("data/meta.json");
    for (const a of meta.areas) for (const s of a.sub_areas) subName[s.id] = s.name;
    let sample = false;
    try {
      const m = await getJson("data/atlas/measured.json");
      D = { ...m, speed: rows(m.speed), quality: rows(m.quality), retention: rows(m.retention) };
    } catch {
      let atlas;
      try { atlas = await getJson("data/atlas.json"); } catch { atlas = await getJson("data/sample_atlas.json"); sample = true; }
      D = derive(atlas);
    }
    $("status").textContent = sample ? "Sample data: the models and numbers below are fictitious placeholders." : "";
    $("status").hidden = !sample;
    $("snapshot").textContent = `Snapshot built ${String(D.generated_at).slice(0, 10)}.`;
    if (window.ATLAS_CONFIG?.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(window.ATLAS_CONFIG.repoUrl)}">Source code</a>.`);
    speedSection();
    retentionSection();
    qualitySection();
  }

  // ---------- shared chart bits ----------
  function marker(shape, x, y, r, cls) {
    if (shape === "square") return `<rect class="${cls}" x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}"/>`;
    if (shape === "diamond") return `<path class="${cls}" d="M${x},${y - r * 1.3}L${x + r * 1.3},${y}L${x},${y + r * 1.3}L${x - r * 1.3},${y}Z"/>`;
    if (shape === "triangle") return `<path class="${cls}" d="M${x},${y - r * 1.3}L${x + r * 1.2},${y + r}L${x - r * 1.2},${y + r}Z"/>`;
    return `<circle class="${cls}" cx="${x}" cy="${y}" r="${r}"/>`;
  }
  const logTicks = (lo, hi) => { const t = []; for (let e = Math.floor(Math.log10(lo)); e <= Math.ceil(Math.log10(hi)); e++) for (const k of [1, 3]) { const v = k * 10 ** e; if (v >= lo && v <= hi) t.push(v); } return t; };
  function tipOn(root, svg) {
    const tip = root.querySelector(".viz-tip");
    svg.querySelectorAll("[data-tip]").forEach((el) => {
      el.onmouseenter = el.onfocus = (e) => {
        tip.innerHTML = el.dataset.tip; tip.hidden = false;
        const box = root.querySelector(".viz-wrap").getBoundingClientRect(), b = el.getBoundingClientRect();
        tip.style.left = Math.min(b.right - box.left + 8, box.width - 190) + "px"; tip.style.top = Math.max(0, b.top - box.top - 10) + "px";
      };
      el.onmouseleave = el.onblur = () => (tip.hidden = true);
    });
  }

  // ---------- A: speed vs parameters ----------
  function speedSection() {
    const root = $("speed");
    const metrics = SPEED.filter((m) => D.speed.some((r) => r.metric === m.id));
    if (!metrics.length) { root.innerHTML = '<p class="muted">No measured speed in this snapshot.</p>'; return; }
    const variants = (mid) => [...new Set(D.speed.filter((r) => r.metric === mid).map((r) => r.variant))];
    const st = { metric: metrics[0].id, variant: null };
    root.innerHTML = `<p class="small">One point per model and quantization, measured on the <strong>4-core CPU with 16 GB</strong> tier.
        Whiskers show ± one standard deviation over repeated runs in the same job. GitHub's x64 runners come with
        different CPU types, and in a replica test generation speed varied by a coefficient of variation of 17–27% between runners,
        so read differences under about a quarter as noise.</p>
      <div class="chart-controls"><label>Task <select class="m">${metrics.map((m) => `<option value="${m.id}">${esc(m.name)}</option>`).join("")}</select></label>
        <label class="vwrap">Quantization <select class="v"></select></label> <span class="small muted count"></span></div>
      <div class="viz-wrap"><svg role="img" aria-label="Measured speed against parameter count"></svg><div class="viz-tip" hidden></div></div><div class="legend"></div>
      <details><summary class="small">Table view</summary><div class="table-wrap"><table class="small tbl"></table></div></details>`;
    const mSel = root.querySelector(".m"), vSel = root.querySelector(".v");
    const setVariants = () => {
      const vs = variants(st.metric).sort((a, b) => D.speed.filter((r) => r.variant === b && r.metric === st.metric).length - D.speed.filter((r) => r.variant === a && r.metric === st.metric).length);
      st.variant = vs[0];
      vSel.innerHTML = vs.map((v) => `<option>${esc(v)}</option>`).join("") + (vs.length > 1 ? '<option value="*">All</option>' : "");
      root.querySelector(".vwrap").hidden = vs.length < 2;
    };
    mSel.onchange = () => { st.metric = mSel.value; setVariants(); draw(); };
    vSel.onchange = () => { st.variant = vSel.value; draw(); };
    setVariants();
    const draw = () => {
      const M = SPEED.find((m) => m.id === st.metric);
      const vs = variants(st.metric);
      const pts = D.speed.filter((r) => r.metric === st.metric && r.params_total && r.value > 0 && (st.variant === "*" || r.variant === st.variant));
      root.querySelector(".count").textContent = `${pts.length} measurement${pts.length === 1 ? "" : "s"}, ${new Set(pts.map((p) => p.model_id)).size} models`;
      const svg = root.querySelector(".viz-wrap svg");
      if (!pts.length) { svg.innerHTML = ""; root.querySelector(".tbl").innerHTML = ""; return; }
      const W = Math.max(320, Math.min(root.clientWidth, 1060)), H = 360, m = { l: 56, r: 16, t: 14, b: 42 };
      const xs = pts.map((p) => p.params_total), ys = pts.flatMap((p) => [p.value, p.value + (p.std || 0)]);
      const x0 = 10 ** Math.floor(Math.log10(Math.min(...xs))), x1 = 10 ** Math.ceil(Math.log10(Math.max(...xs)));
      const y0 = 10 ** Math.floor(Math.log10(Math.min(...pts.map((p) => Math.max(1e-3, p.value - (p.std || 0)))))), y1 = 10 ** Math.ceil(Math.log10(Math.max(...ys)));
      const X = (v) => m.l + ((Math.log10(v) - Math.log10(x0)) / (Math.log10(x1) - Math.log10(x0) || 1)) * (W - m.l - m.r);
      const Y = (v) => H - m.b - ((Math.log10(Math.max(v, y0)) - Math.log10(y0)) / (Math.log10(y1) - Math.log10(y0) || 1)) * (H - m.t - m.b);
      let g = "";
      for (const v of logTicks(y0, y1)) g += `<line class="grid" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(v)}"/><text class="tick" x="${m.l - 6}" y="${Y(v) + 4}" text-anchor="end">${fmtNum(v)}</text>`;
      for (const v of logTicks(x0, x1)) g += `<line class="grid" x1="${X(v)}" x2="${X(v)}" y1="${m.t}" y2="${H - m.b}"/><text class="tick" x="${X(v)}" y="${H - m.b + 16}" text-anchor="middle">${fmtP(v)}</text>`;
      g += `<text class="axis" x="${(W + m.l) / 2}" y="${H - 6}" text-anchor="middle">Parameters (log scale)</text>`;
      g += `<text class="axis" transform="translate(13 ${(H - m.b + m.t) / 2}) rotate(-90)" text-anchor="middle">${esc(M.unit)} (log scale)</text>`;
      const shapeOf = (v) => MARK[Math.max(0, vs.indexOf(v)) % MARK.length];
      for (const p of pts) {
        const cx = X(p.params_total), cy = Y(p.value);
        if (p.std) g += `<line class="err" x1="${cx}" x2="${cx}" y1="${Y(p.value - p.std)}" y2="${Y(p.value + p.std)}"/>`;
        const tip = `<strong>${esc(short(p.model_id))}</strong> · ${esc(p.variant)}<div>${fmtNum(p.value)}${p.std != null ? " ± " + fmtNum(p.std) : ""} ${esc(M.unit)}${p.n_repeats ? ` (${p.n_repeats} runs)` : ""}</div><div>${fmtP(p.params_total)} · ${esc(subName[p.sub_area] || p.sub_area)}</div><div class="muted">${esc(p.hardware || "")}</div>`;
        g += `<g tabindex="0" data-tip="${esc(tip)}">${marker(st.variant === "*" ? shapeOf(p.variant) : "circle", cx, cy, 3.6, "pt m")}</g>`;
      }
      svg.setAttribute("viewBox", `0 0 ${W} ${H}`); svg.setAttribute("width", W); svg.setAttribute("height", H);
      svg.innerHTML = g;
      tipOn(root, svg);
      const legend = st.variant === "*" ? `<p class="small muted">Marker shape = quantization: ${vs.map((v) => `${esc(v)} ${{ circle: "●", square: "■", diamond: "◆", triangle: "▲" }[shapeOf(v)]}`).join(", ")}.</p>` : "";
      root.querySelector(".legend").innerHTML = legend;
      const sorted = [...pts].sort((a, b) => (M.lower ? a.value - b.value : b.value - a.value));
      root.querySelector(".tbl").innerHTML = `<thead><tr><th>Model</th><th>Quant</th><th>Parameters</th><th>Task</th><th class="num">${esc(M.unit)}</th><th class="num">± std</th><th>Runs</th><th>CPU</th></tr></thead><tbody>` +
        sorted.map((p) => `<tr><td><a href="index.html#task=${encodeURIComponent(p.sub_area)}">${esc(p.model_id)}</a></td><td>${esc(p.variant)}</td><td>${fmtP(p.params_total)}</td><td>${esc(subName[p.sub_area] || p.sub_area)}</td><td class="num">${fmtNum(p.value)}</td><td class="num">${p.std != null ? fmtNum(p.std) : ""}</td><td>${p.n_repeats ?? ""}</td><td class="small">${esc(p.hardware || "")}</td></tr>`).join("") + "</tbody>";
    };
    draw();
    window.addEventListener("resize", draw);
  }

  // ---------- B: retention ladder ----------
  function retentionSection() {
    const root = $("retention");
    const meas = D.retention.filter((r) => r.evidence_level === "MEASURED" && r.bits_per_weight);
    const est = D.retention.filter((r) => r.evidence_level !== "MEASURED" && r.bits_per_weight);
    if (!meas.length && !est.length) { root.innerHTML = '<p class="muted">No quantization results in this snapshot.</p>'; return; }
    const models = [...new Set(meas.map((r) => r.model_id))].sort((a, b) => (meas.find((r) => r.model_id === a).params_total || 0) - (meas.find((r) => r.model_id === b).params_total || 0));
    const metric = (meas[0] || est[0]).metric;
    const st = { est: !meas.length };
    root.innerHTML = `<p class="small">Each line is one model with every quantization level MEASURED: its score as a percentage of the same model at full precision
        (${esc(metricText(metric) || "the task metric")}). ${models.length} model${models.length === 1 ? "" : "s"} measured so far; ${new Set(est.map((r) => r.model_id)).size} more have PREDICTED values taken from a curated table by quantization type and model size, drawn as hollow points when shown.
        The evaluation samples are small, so the 95% intervals are wide (a median of about 35 points in the 2026-12 runs): read single dips as noise, and the drop below about 4 bits per weight as the signal.
        Values above 100% were capped at 100.</p>
      <div class="chart-controls"><label><input type="checkbox" class="est"${st.est ? " checked" : ""}> Show PREDICTED points</label></div>
      <div class="viz-legend" aria-label="Models">${models.map((mid, i) => `<span class="small"><svg width="22" height="10" aria-hidden="true"><line x1="1" y1="5" x2="21" y2="5" style="stroke:var(--series-${(i % 8) + 1})" stroke-width="2.5" stroke-dasharray="${DASH[i % 8]}"/></svg> ${esc(short(mid))}</span>`).join(" ")}</div>
      <div class="viz-wrap"><svg role="img" aria-label="Quality retained against bits per weight"></svg><div class="viz-tip" hidden></div></div>
      <details><summary class="small">Table view</summary><div class="table-wrap"><table class="small tbl"></table></div></details>`;
    root.querySelector(".est").onchange = (e) => { st.est = e.target.checked; draw(); };
    const draw = () => {
      const svg = root.querySelector(".viz-wrap svg");
      const W = Math.max(320, Math.min(root.clientWidth, 1060)), H = 340, m = { l: 48, r: 16, t: 14, b: 42 };
      const all = meas.concat(st.est ? est : []);
      const bx = all.map((r) => r.bits_per_weight), vy = all.map((r) => r.retained_pct);
      const x0 = Math.max(1, Math.floor(Math.min(...bx))), x1 = Math.ceil(Math.max(...bx, 8.5));
      const y0 = Math.max(0, Math.floor(Math.min(...vy, 80) / 10) * 10), y1 = Math.max(105, Math.ceil(Math.max(...vy) / 5) * 5);
      const X = (v) => m.l + ((Math.log2(v) - Math.log2(x0)) / (Math.log2(x1) - Math.log2(x0))) * (W - m.l - m.r);
      const Y = (v) => H - m.b - ((v - y0) / (y1 - y0)) * (H - m.t - m.b);
      let g = "";
      for (let v = y0; v <= y1; v += y1 - y0 > 40 ? 20 : 10) g += `<line class="grid" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(v)}"/><text class="tick" x="${m.l - 6}" y="${Y(v) + 4}" text-anchor="end">${v}</text>`;
      for (const v of [1.58, 2, 3, 4, 5, 6, 8, 16].filter((v) => v >= x0 && v <= x1)) g += `<line class="grid" x1="${X(v)}" x2="${X(v)}" y1="${m.t}" y2="${H - m.b}"/><text class="tick" x="${X(v)}" y="${H - m.b + 16}" text-anchor="middle">${v}</text>`;
      g += `<line class="edge" x1="${m.l}" x2="${W - m.r}" y1="${Y(100)}" y2="${Y(100)}"/><text class="tick" x="${W - m.r}" y="${Y(100) - 4}" text-anchor="end">full precision = 100%</text>`;
      g += `<text class="axis" x="${(W + m.l) / 2}" y="${H - 6}" text-anchor="middle">Bits per weight (log scale)</text>`;
      g += `<text class="axis" transform="translate(13 ${(H - m.b + m.t) / 2}) rotate(-90)" text-anchor="middle">Quality retained (%)</text>`;
      const tipOf = (r) => `<strong>${esc(short(r.model_id))}</strong> · ${esc(r.variant)}<div>${fmtNum(r.retained_pct)}% retained ${r.evidence_level}</div><div>${fmtNum(r.bits_per_weight)} bits/weight · vs ${esc((r.vs || "").split("::").pop())}</div>`;
      if (st.est) for (const r of est) g += `<g tabindex="-1" data-tip="${esc(tipOf(r))}">${marker("circle", X(r.bits_per_weight), Y(r.retained_pct), 2.6, "pt e")}</g>`;
      models.forEach((mid, i) => {
        const pts = meas.filter((r) => r.model_id === mid).sort((a, b) => a.bits_per_weight - b.bits_per_weight);
        const col = `var(--series-${(i % 8) + 1})`;
        g += `<path class="rline" style="stroke:${col}" stroke-dasharray="${DASH[i % 8]}" d="${pts.map((r, k) => (k ? "L" : "M") + X(r.bits_per_weight) + "," + Y(r.retained_pct)).join("")}"/>`;
        for (const r of pts) g += `<g tabindex="0" data-tip="${esc(tipOf(r))}"><circle cx="${X(r.bits_per_weight)}" cy="${Y(r.retained_pct)}" r="3.6" style="fill:${col};stroke:${col}"/></g>`;
      });
      svg.setAttribute("viewBox", `0 0 ${W} ${H}`); svg.setAttribute("width", W); svg.setAttribute("height", H);
      svg.innerHTML = g;
      tipOn(root, svg);
      const tb = all.slice().sort((a, b) => a.model_id.localeCompare(b.model_id) || b.bits_per_weight - a.bits_per_weight);
      root.querySelector(".tbl").innerHTML = `<thead><tr><th>Model</th><th>Variant</th><th class="num">Bits/weight</th><th class="num">Retained %</th><th>Evidence</th><th>Reference</th></tr></thead><tbody>` +
        tb.map((r) => `<tr><td>${esc(r.model_id)}</td><td>${esc(r.variant)}</td><td class="num">${fmtNum(r.bits_per_weight)}</td><td class="num">${fmtNum(r.retained_pct)}</td><td>${ev(r.evidence_level)}</td><td><code>${esc((r.vs || "").split("::").pop())}</code></td></tr>`).join("") + "</tbody>";
    };
    draw();
    window.addEventListener("resize", draw);
  }

  // ---------- C: measured quality tables ----------
  function qualitySection() {
    const root = $("quality");
    if (!D.quality.length) { root.innerHTML = '<p class="muted">No measured quality scores in this snapshot.</p>'; return; }
    const order = meta.areas.flatMap((a) => a.sub_areas.map((s) => s.id));
    const metricName = {};
    for (const a of meta.areas) for (const s of a.sub_areas) for (const mm of s.metrics || []) metricName[mm.id] = mm.name;
    const groups = new Map();
    for (const q of D.quality) { const k = q.sub_area + "|" + q.metric; if (!groups.has(k)) groups.set(k, []); groups.get(k).push(q); }
    const keys = [...groups.keys()].sort((a, b) => order.indexOf(a.split("|")[0]) - order.indexOf(b.split("|")[0]) || a.localeCompare(b));
    const refOf = (sub) => D.references.find((r) => r.sub_area === sub);
    root.innerHTML = `<p class="small">Scores this project measured with a fixed protocol per task (settings in each row's tooltip). There is no open state-of-the-art
        score on these exact protocols, so the percentage column is relative to the <strong>best model measured here</strong> for the task, not to the best open model overall.
        Models are ranked by that percentage; the raw metric is shown next to it.</p>` +
      keys.map((k) => {
        const [sub, metric] = k.split("|");
        const rs = groups.get(k);
        const lower = rs[0].higher_is_better === false;
        rs.sort((a, b) => (b.norm_score ?? -1) - (a.norm_score ?? -1) || (lower ? a.value - b.value : b.value - a.value));
        const ref = refOf(sub);
        const row = (q, i) => `<tr title="${esc(q.settings || "")}"><td class="num">${i + 1}</td><td><a href="https://huggingface.co/${esc(q.model_id)}" target="_blank" rel="noopener">${esc(q.model_id)}</a></td><td>${esc(q.variant)}</td><td class="num">${fmtP(q.params_total)}</td><td>${window.ATLAS_LIC ? window.ATLAS_LIC.badge(q.license_tier) : esc(q.license_tier || "?")}</td><td class="num">${fmtNum(q.value)}</td><td class="num">${q.norm_score != null ? Math.round(q.norm_score) + "%" : ""}</td></tr>`;
        const head = `<thead><tr><th class="num">#</th><th>Model</th><th>Variant</th><th class="num">Params</th><th>License</th><th class="num">${esc(metricName[metric] || metric)}${lower ? " (lower is better)" : ""}</th><th class="num">% of best measured</th></tr></thead>`;
        const top = rs.slice(0, 10), rest = rs.slice(10);
        return `<div class="qual-task"><h3>${esc(subName[sub] || sub)} · ${esc(metricName[metric] || metric)} <span class="small muted">${rs.length} rows ${ev("MEASURED")}</span></h3>
          ${ref ? `<p class="small muted">Best measured: ${esc(ref.model_id)} (as of ${esc(ref.as_of)}). <a href="index.html#task=${encodeURIComponent(sub)}&ev=quality">Open in the atlas</a>.</p>` : ""}
          <div class="table-wrap"><table class="small">${head}<tbody>${top.map(row).join("")}</tbody></table></div>
          ${rest.length ? `<details><summary class="small">Show ${rest.length} more</summary><div class="table-wrap"><table class="small">${head}<tbody>${rest.map((q, i) => row(q, i + 10)).join("")}</tbody></table></div></details>` : ""}</div>`;
      }).join("");
  }

  init().catch((e) => { $("status").hidden = false; $("status").innerHTML = `<span class="error">Could not load the measured data: ${esc(e.message)}</span>`; });
})();
