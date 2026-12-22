// Findings page, sections 2-4: Pareto fronts (data/pareto.json), family effects under quantization
// (data/family.json) and the two-year month-by-month replay (data/retro.json). All three files are
// written by tools/build_findings.py from paper/analyses.py; no numbers are written here.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const NS = "http://www.w3.org/2000/svg";
  const short = (m) => String(m).split("/").pop();
  const trunc = (m, n = 30) => { const s = short(m); return s.length <= n ? esc(s) : `<span title="${esc(s)}">${esc(s.slice(0, n - 1))}…</span>`; };
  const f1 = (v, d = 1) => (v == null ? "–" : (+v).toFixed(d));
  const mx = (v) => (v == null ? "–" : v >= 10 ? Math.round(v) + "×" : (+v).toFixed(1) + "×");
  const median = (a) => { const s = a.filter((x) => x != null).sort((x, y) => x - y); if (!s.length) return null; const k = s.length >> 1; return s.length % 2 ? s[k] : (s[k - 1] + s[k]) / 2; };
  const scoreClass = (r) => (r == null ? "s0" : r < 40 ? "s1" : r < 60 ? "s2" : r < 75 ? "s3" : r < 90 ? "s4" : "s5");
  const tiles = (id, T) => { $(id).innerHTML = T.map(([n, l]) => `<div class="tile"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join(""); };
  const json = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u + " " + r.status); return r.json(); });

  function el(tag, attrs, parent, text) {
    const e = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function niceTicks(lo, hi, n = 4) {
    const raw = (hi - lo) / n, k = 10 ** Math.floor(Math.log10(raw || 1));
    const step = [0.1, 0.2, 0.25, 0.5, 1, 2, 2.5, 5, 10].map((f) => f * k).find((v) => (hi - lo) / v <= n + 1);
    const out = []; for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(+v.toFixed(6));
    return out;
  }
  // Phones: draw charts narrower instead of shrinking a 640-wide drawing, so labels stay readable.
  const NARROW = window.matchMedia("(max-width: 640px)").matches;
  const NARROW_W = 380;
  // Split a long axis title into two lines of about equal length.
  function twoLines(s) {
    const mid = s.length / 2, cuts = [...s.matchAll(/ /g)].map((m) => m.index).sort((a, b) => Math.abs(a - mid) - Math.abs(b - mid));
    return cuts.length ? [s.slice(0, cuts[0]), s.slice(cuts[0] + 1)] : [s];
  }
  // Generic chart frame: linear or log axes, optional reversal, gridlines, axis titles.
  function frame({ W = 640, H = 300, P = { l: 52, r: 14, t: 10, b: 40 }, x, y, xlab, ylab, aria }) {
    const xl = NARROW && xlab.length > 48 ? twoLines(xlab) : [xlab];
    if (NARROW) { W = Math.min(W, NARROW_W); H += (xl.length - 1) * 14; P = { ...P, b: P.b + (xl.length - 1) * 14 }; }
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": aria, class: "fchart" });
    const sx = (v) => { const [a, b] = x.log ? [Math.log10(x.lo), Math.log10(x.hi)] : [x.lo, x.hi]; let t = ((x.log ? Math.log10(v) : v) - a) / (b - a); if (x.rev) t = 1 - t; return P.l + t * (W - P.l - P.r); };
    const sy = (v) => { let t = (v - y.lo) / (y.hi - y.lo); if (y.rev) t = 1 - t; return H - P.b - t * (H - P.t - P.b); };
    const g = el("g", { class: "grid" }, svg);
    const xt = x.ticks || (x.log ? logTicks(x.lo, x.hi) : niceTicks(x.lo, x.hi, 5));
    for (const v of xt) { el("line", { x1: sx(v), x2: sx(v), y1: P.t, y2: H - P.b }, g); el("text", { x: sx(v), y: H - P.b + 13, "text-anchor": "middle", class: "tick" }, g, x.fmt ? x.fmt(v) : v); }
    for (const v of (y.ticks || niceTicks(y.lo, y.hi))) { el("line", { x1: P.l, x2: W - P.r, y1: sy(v), y2: sy(v) }, g); el("text", { x: P.l - 5, y: sy(v) + 3, "text-anchor": "end", class: "tick" }, g, y.fmt ? y.fmt(v) : v); }
    xl.forEach((s, i) => el("text", { x: (P.l + W - P.r) / 2, y: H - 6 - (xl.length - 1 - i) * 14, "text-anchor": "middle", class: "axis" }, svg, s));
    const cy = (P.t + H - P.b) / 2;
    el("text", { x: 12, y: cy, transform: `rotate(-90 12 ${cy})`, "text-anchor": "middle", class: "axis" }, svg, ylab);
    return { svg, sx, sy };
  }
  function logTicks(lo, hi) {
    const out = [];
    for (let e = Math.floor(Math.log10(lo)); e <= Math.ceil(Math.log10(hi)); e++) for (const m of [1, 2, 5]) { const v = m * 10 ** e; if (v >= lo && v <= hi) out.push(v); }
    return out.length > 8 ? out.filter((v) => /^1/.test(String(v)) || /^0\.0*1$/.test(String(v))) : out;
  }
  const fmtNum = (v) => (v >= 1000 ? `${v / 1000}k` : v >= 1 ? String(+v.toFixed(2)) : String(+v.toPrecision(2)));

  // ------------------------------------------------------------------ Pareto
  function pareto(P) {
    const M = P.metrics;
    const tot = M.reduce((a, d) => a + d.n, 0), dom = M.reduce((a, d) => a + d.dominated, 0);
    tiles("par-tiles", [
      [`${Math.round((100 * dom) / tot)}%`, `of ${tot} scored edge models across ${M.length} benchmarks are dominated: another model is at least as good, as fast and as small`],
      [mx(median(M.map((d) => d.speedup))), `median speed-up from taking the fastest model within ${P.near_pct}% of the top score instead of the top model (largest ${mx(Math.max(...M.map((d) => d.speedup)))})`],
      [mx(median(M.map((d) => d.memsave))), `median memory saving from the smallest file within ${P.near_pct}% of the top score (largest ${mx(Math.max(...M.map((d) => d.memsave)))})`],
    ]);
    $("par-table").innerHTML = `<thead><tr><th>Benchmark (speed unit)</th><th>Models</th><th>On the joint front</th><th>Top score</th>
      <th>Fastest within ${P.near_pct}%</th><th>Speed-up</th><th>Memory saving</th></tr></thead><tbody>${M.map((d) => `<tr>
      <th scope="row">${esc(d.label)} <span class="muted">(${esc(d.speed_name)})</span></th><td class="num">${d.n}</td>
      <td class="num"><span class="bar2" aria-hidden="true"><span style="width:${(100 * d.front_joint) / d.n}%"></span></span>${d.front_joint} <span class="muted">(${Math.round((100 * d.front_joint) / d.n)}%)</span></td>
      <td>${trunc(d.top.model)} <span class="muted">${esc(d.top.quant)}</span></td>
      <td>${trunc(d.fastest_near.model)} <span class="muted">${esc(d.fastest_near.quant)}</span></td>
      <td class="num">${mx(d.speedup)}</td><td class="num">${mx(d.memsave)}</td></tr>`).join("")}</tbody>`;
    const sel = $("par-metric");
    sel.innerHTML = M.map((d) => `<option value="${esc(d.metric)}">${esc(d.label)} (${d.n} models)</option>`).join("");
    sel.value = M.some((d) => d.metric === "ifeval") ? "ifeval" : M[0].metric;
    const draw = () => {
      const d = M.find((x) => x.metric === sel.value);
      const pts = d.points; // model, quality, speed, gb, quant, joint, speed_front, mem_front, params
      const sp = pts.map((p) => p[2]).filter((v) => v > 0), q = pts.map((p) => p[1]);
      const qlo = Math.min(...q), qhi = Math.max(...q), pad = (qhi - qlo) * 0.06 || 1;
      const { svg, sx, sy } = frame({
        x: { lo: Math.min(...sp) / 1.3, hi: Math.max(...sp) * 1.3, log: true, rev: !d.faster_is_higher, fmt: fmtNum },
        y: { lo: qlo - pad, hi: qhi + pad, rev: !d.higher_is_better },
        xlab: `Speed on the 4-core, 16 GB CPU (${d.speed_name}, log scale; faster to the right)`, ylab: `${d.label}${d.higher_is_better ? "" : " (lower is better, shown up)"}`,
        aria: `${d.label}: quality against measured speed for every fitting file`,
      });
      // running best by speed (faster first): the quality-speed front, as a dashed step
      const better = (a, b) => (d.higher_is_better ? a > b : a < b);
      const bySpeed = [...pts].filter((p) => p[2] > 0).sort((a, b) => (d.faster_is_higher ? b[2] - a[2] : a[2] - b[2]));
      const stepPts = []; let best = null;
      for (const p of bySpeed) if (best == null || better(p[1], best)) { best = p[1]; stepPts.push([sx(p[2]), sy(p[1])]); }
      if (stepPts.length) el("path", { d: `M${stepPts[0][0]},${stepPts[0][1]}` + stepPts.slice(1).map(([x, y]) => `H${x}V${y}`).join(""), class: "front-line" }, svg);
      for (const p of [...pts].sort((a, b) => a[5] - b[5])) {
        const [m, qq, s, gb, qu, j] = p;
        if (!(s > 0)) continue;
        const c = el("circle", { cx: sx(s), cy: sy(qq), r: j ? 3.6 : 2.8, class: j ? "pt-front" : "pt-dom" }, svg);
        el("title", {}, c, `${short(m)} ${qu}: ${qq} · ${fmtNum(s)} ${d.speed_name} · ${gb} GB file${j ? " · on the joint front" : " · dominated"}`);
      }
      $("par-chart").replaceChildren(svg);
      const front = pts.filter((p) => p[5]).sort((a, b) => (d.higher_is_better ? b[1] - a[1] : a[1] - b[1]));
      const seen = new Set();
      $("par-front").innerHTML = `<summary>Table: the ${d.front_joint} models on the joint front</summary><div class="table-wrap"><table>
        <thead><tr><th>Model</th><th>File</th><th>${esc(d.label)}</th><th>Speed (${esc(d.speed_name)})</th><th>File size</th></tr></thead><tbody>${front.map((p) => {
          const first = !seen.has(p[0]); seen.add(p[0]);
          return `<tr><td>${first ? trunc(p[0], 40) : ""}</td><td>${esc(p[4])}</td><td class="num">${p[1]}</td><td class="num">${fmtNum(p[2])}</td><td class="num">${p[3]} GB</td></tr>`;
        }).join("")}</tbody></table></div>`;
    };
    sel.onchange = draw;
    draw();
    $("par-method").textContent = P.method;
  }

  // ------------------------------------------------------------------ Family effects
  const FAM_STYLE = ["series-1", "series-2", "series-3", "series-4", "series-5", "series-6", "series-7"];
  const MARK = ["circle", "square", "triangle", "diamond", "tri-down", "plus", "circle"];
  function marker(svg, shape, x, y, r, cls) {
    const pts = { triangle: [[0, -1.2], [1.1, 0.8], [-1.1, 0.8]], "tri-down": [[0, 1.2], [1.1, -0.8], [-1.1, -0.8]], diamond: [[0, -1.3], [1.2, 0], [0, 1.3], [-1.2, 0]] }[shape];
    if (shape === "square") return el("rect", { x: x - r, y: y - r, width: 2 * r, height: 2 * r, class: cls }, svg);
    if (shape === "plus") return el("path", { d: `M${x - r},${y}H${x + r}M${x},${y - r}V${y + r}`, class: cls + " plus" }, svg);
    if (pts) return el("polygon", { points: pts.map(([a, b]) => `${x + a * r},${y + b * r}`).join(" "), class: cls }, svg);
    return el("circle", { cx: x, cy: y, r, class: cls }, svg);
  }

  function family(F) {
    const bf = F.text.filter((t) => ["BF16", "F16"].includes(t.reference) && t.kld.Q4_K_M != null);
    const lo = bf.reduce((a, b) => (b.kld.Q4_K_M < a.kld.Q4_K_M ? b : a), bf[0]), hi = bf.reduce((a, b) => (b.kld.Q4_K_M > a.kld.Q4_K_M ? b : a), bf[0]);
    const grp = (k) => F.embeddings.filter((e) => e.backbone === k);
    const below = (a, key) => a.filter((e) => e[key] != null && e[key] < 95).length;
    const enc = grp("encoder"), dec = grp("decoder");
    const T = [];
    if (lo && hi) T.push([`${(hi.kld.Q4_K_M / lo.kld.Q4_K_M).toFixed(1)}×`, `spread in 4-bit (Q4_K_M) loss between text models of similar size: ${short(hi.model)} (${hi.kld.Q4_K_M.toFixed(3)} KL divergence) against ${short(lo.model)} (${lo.kld.Q4_K_M.toFixed(3)})`]);
    if (enc.length && dec.length) T.push([`${f1(median(dec.map((e) => e.i8)))}% vs ${f1(median(enc.map((e) => e.i8)))}%`, `median nDCG@10 kept under INT8 by embedding models on a decoder-LLM backbone (${dec.length}) against encoders (${enc.length}); ${below(dec, "i8")} and ${below(enc, "i8")} fall below 95%`]);
    const asrBad = F.asr.filter((a) => a.w4 > 1).length;
    T.push([`${asrBad} of ${F.asr.length}`, "speech recognizers that lose more than 1 WER point at simulated 4-bit"]);
    tiles("fam-tiles", T);

    // A: KLD at Q4_K_M against params, one series per family
    const fams = [...new Set(F.text.map((t) => t.family))];
    const pts = F.text.filter((t) => t.kld.Q4_K_M != null && t.params_b > 0);
    const ks = pts.map((t) => t.kld.Q4_K_M);
    const a = frame({ W: 640, H: 300, x: { lo: Math.min(...pts.map((t) => t.params_b)) / 1.4, hi: Math.max(...pts.map((t) => t.params_b)) * 1.4, log: true, ticks: [0.5, 1, 2, 4, 8].filter((v) => v >= Math.min(...pts.map((t) => t.params_b)) / 1.4 && v <= Math.max(...pts.map((t) => t.params_b)) * 1.4), fmt: (v) => v + "B" },
      y: { lo: 0, hi: Math.max(...ks) * 1.12 }, xlab: "Parameters (log scale)", ylab: "KL divergence at Q4_K_M (lower is better)", aria: "Text models: 4-bit loss against size, by family" });
    fams.forEach((f, i) => {
      const s = pts.filter((t) => t.family === f).sort((x, y) => x.params_b - y.params_b);
      const main = s.filter((t) => ["BF16", "F16"].includes(t.reference));
      // one line per generation (name without its size, e.g. Qwen3 vs Qwen2.5), so lines never join generations
      const gen = (t) => short(t.model).replace(/[-_]?\d+(\.\d+)?[BbMm]\b.*$/, "");
      for (const g of new Set(main.map(gen))) {
        const line = main.filter((t) => gen(t) === g);
        if (line.length > 1) el("path", { d: line.map((t, k) => `${k ? "L" : "M"}${a.sx(t.params_b)},${a.sy(t.kld.Q4_K_M)}`).join(""), class: `fam-line ${FAM_STYLE[i % 7]}` }, a.svg);
      }
      for (const t of s) {
        const hollow = !["BF16", "F16"].includes(t.reference);
        const mk = marker(a.svg, MARK[i % 7], a.sx(t.params_b), a.sy(t.kld.Q4_K_M), 3.4, `fam-pt ${FAM_STYLE[i % 7]}${hollow ? " hollow" : ""}`);
        el("title", {}, mk, `${short(t.model)} (${t.family}, ${t.params_b}B): KL divergence ${t.kld.Q4_K_M} at Q4_K_M, reference ${t.reference}`);
      }
      const last = main[main.length - 1] || s[s.length - 1];
      if (last) el("text", { x: a.sx(last.params_b) + 6, y: a.sy(last.kld.Q4_K_M) + 3, class: `dlabel ${FAM_STYLE[i % 7]}` }, a.svg, f);
    });
    $("fam-text-chart").replaceChildren(a.svg);
    $("fam-text-table").innerHTML = `<summary>Table: KL divergence per model and quantization</summary><div class="table-wrap"><table>
      <thead><tr><th>Family</th><th>Model</th><th>Params</th>${F.quants.map((q) => `<th>${esc(q)}</th>`).join("")}<th>Reference</th></tr></thead><tbody>${F.text.map((t) =>
        `<tr><td>${esc(t.family)}</td><td>${esc(short(t.model))}</td><td class="num">${f1(t.params_b)}B</td>${F.quants.map((q) => `<td class="num">${t.kld[q] != null ? t.kld[q].toFixed(3) : "–"}</td>`).join("")}<td>${esc(t.reference)}${["BF16", "F16"].includes(t.reference) ? "" : " ‡"}</td></tr>`).join("")}</tbody></table></div>
      <p class="small muted">‡ measured against the Q8_0 file, not the 16-bit model, so not comparable with the other rows.</p>`;

    // B: embeddings, % of FP32 kept, strip per backbone x method
    const rowsB = [["encoder", "w4", "Encoder, 4-bit"], ["encoder", "i8", "Encoder, INT8"], ["decoder", "w4", "Decoder LLM, 4-bit"], ["decoder", "i8", "Decoder LLM, INT8"]];
    const b = strip({ rows: rowsB.map(([k, key, lab]) => ({ lab: `${lab} (n=${F.embeddings.filter((e) => e.backbone === k && e[key] != null).length})`, cls: key === "w4" ? "series-1" : "series-2", shape: key === "w4" ? "circle" : "square",
      vals: F.embeddings.filter((e) => e.backbone === k && e[key] != null).map((e) => ({ v: e[key], t: `${short(e.model)}: ${f1(e[key])}% of FP32 nDCG@10` })) })),
      lo: 70, hi: 105, ref: 95, xlab: "% of FP32 nDCG@10 kept (below 70 drawn at 70)", aria: "Embedding models: quality kept under 4-bit and INT8, by backbone" });
    $("fam-emb-chart").replaceChildren(b);
    // C: speech recognition, WER change per architecture
    const fam = F.asr_families.filter((k) => F.asr.some((x) => x.family === k));
    const rowsC = [];
    for (const k of fam) for (const [key, lab, cls, shape] of [["w4", "4-bit", "series-1", "circle"], ["i8", "INT8", "series-2", "square"]]) {
      const v = F.asr.filter((x) => x.family === k && x[key] != null);
      if (v.length) rowsC.push({ lab: `${k.replace(" (Parakeet, Canary)", "").replace("Self-supervised CTC", "Self-supervised")}, ${lab} (n=${v.length})`, cls, shape, vals: v.map((x) => ({ v: x[key], t: `${short(x.model)}: ${x[key] >= 0 ? "+" : ""}${f1(x[key], 2)} WER points (FP32 WER ${f1(x.fp32_wer, 2)})` })) });
    }
    $("fam-asr-chart").replaceChildren(strip({ rows: rowsC, lo: -1, hi: 5, ref: 0, xlab: "Change in WER, points (worse to the right; capped at 5)", aria: "Speech recognition: WER change under 4-bit and INT8, by architecture" }));
    const asrRows = fam.map((k) => { const a2 = F.asr.filter((x) => x.family === k); const i8 = a2.map((x) => x.i8).filter((v) => v != null);
      return `<tr><td>${esc(k)}</td><td class="num">${a2.length}</td><td class="num">${f1(median(a2.map((x) => x.w4)), 2)} / ${f1(Math.max(...a2.map((x) => x.w4)), 2)}</td><td class="num">${i8.length ? `${f1(median(i8), 2)} / ${f1(Math.max(...i8), 2)}` : "–"}</td></tr>`; }).join("");
    const embRows = [["decoder", "Decoder LLM"], ["encoder", "Encoder (BERT-style)"]].map(([k, n]) => { const e = grp(k); return e.length ? `<tr><td>${n}</td><td class="num">${e.length}</td><td class="num">${f1(median(e.map((x) => x.w4)))}% (${below(e, "w4")} below 95%)</td><td class="num">${f1(median(e.map((x) => x.i8)))}% (${below(e, "i8")} below 95%)</td></tr>` : ""; }).join("");
    $("fam-other-table").innerHTML = `<summary>Table: embeddings and speech recognition by family</summary><div class="table-wrap"><table>
      <thead><tr><th>Embeddings backbone</th><th>Models</th><th>Simulated 4-bit, median</th><th>INT8 dynamic, median</th></tr></thead><tbody>${embRows}</tbody></table>
      <table><thead><tr><th>Speech architecture</th><th>Models</th><th>Simulated 4-bit, WER change median / worst</th><th>INT8 dynamic, median / worst</th></tr></thead><tbody>${asrRows}</tbody></table></div>`;
    $("fam-method").textContent = F.method;
  }

  function strip({ rows, lo, hi, ref, xlab, aria }) {
    // Phones: row labels go above their row, not beside it.
    const W = 640, rh = NARROW ? 40 : 24, P = { l: NARROW ? 14 : 190, r: 14, t: 8, b: 38 }, H = P.t + P.b + rows.length * rh;
    const { svg, sx } = frame({ W, H, P, x: { lo, hi }, y: { lo: 0, hi: 1, ticks: [] }, xlab, ylab: "", aria });
    el("line", { x1: sx(ref), x2: sx(ref), y1: P.t, y2: H - P.b, class: "refline" }, svg);
    rows.forEach((r, i) => {
      const y = P.t + rh * i + (NARROW ? 27 : rh / 2);
      if (NARROW) el("text", { x: P.l, y: y - 15, class: "tick rowlab" }, svg, r.lab);
      else el("text", { x: P.l - 6, y: y + 3, "text-anchor": "end", class: "tick rowlab" }, svg, r.lab);
      r.vals.forEach((o, j) => {
        const v = Math.max(lo, Math.min(hi, o.v));
        const mk = marker(svg, r.shape, sx(v), y + ((j % 5) - 2) * 2.2, 2.6, `strip-pt ${r.cls}`);
        el("title", {}, mk, o.t);
      });
      const m = median(r.vals.map((o) => o.v));
      if (m != null) el("line", { x1: sx(Math.max(lo, Math.min(hi, m))), x2: sx(Math.max(lo, Math.min(hi, m))), y1: y - 9, y2: y + 9, class: "median-tick" }, svg);
    });
    return svg;
  }

  // ------------------------------------------------------------------ Retrospective
  function retro(R) {
    const mon = R.months, last = mon.length - 1;
    const mlab = (d, k) => (k === last ? "Dec 1 '26" : new Date(d + "T00:00:00Z").toLocaleString("en", { month: "short", timeZone: "UTC" }) + " '" + d.slice(2, 4));
    const gap = R.rows.filter((r) => r.has_larger && !r.under_review);
    const both = gap.filter((r) => r.ratio[0] != null && r.ratio[last] != null); // same sub-areas at both dates
    const medAt = (k) => median(both.map((r) => r.ratio[k]));
    const in26 = R.rows.filter((r) => r.new_best_edge.some((k) => mon[k] > "2025-12-31")).length;
    const rel26 = R.releases.reduce((a, v, k) => a + (mon[k] > "2025-12-31" ? v : 0), 0), sc26 = R.releases_scored.reduce((a, v, k) => a + (mon[k] > "2025-12-31" ? v : 0), 0);
    tiles("retro-tiles", [
      [`${f1(medAt(0), 0)}% → ${f1(medAt(last), 0)}%`, `median score of the best model that fits 16 GB, as % of the best open model released by then: end of 2024 against today, over the ${both.length} sub-areas with a score at both dates and a larger model to compare with`],
      [`${in26} of ${R.rows.length}`, "sub-areas where a new best model that fits 16 GB was released in 2026"],
      [`${sc26} of ${rel26}`, "edge models released in 2026 that already carry a published or measured score in the atlas"],
    ]);
    const head = `<thead><tr><th scope="col">Sub-area (benchmark)</th>${mon.map((d, k) => `<th scope="col" class="mcol" title="${esc(d)}">${(["01", "07"].includes(d.slice(5, 7)) && k > 1 && k < last - 1) || k === 0 || k === last ? esc(mlab(d, k)) : `<span class="sr-only">${esc(d.slice(0, 7))}</span>`}</th>`).join("")}</tr></thead>`;
    const cell = (v, t) => `<td class="hm ${scoreClass(v)}" title="${esc(t)}">${v == null ? '<span class="sr-only">no model</span>' : Math.round(v)}</td>`;
    const name = (r) => `${esc(r.sub.split(".")[1].replace(/_/g, " "))} <span class="muted">(${esc(r.label)})</span>${r.under_review ? "*" : ""}`;
    $("retro-heat").innerHTML = head + `<tbody>${R.rows.filter((r) => r.has_larger).map((r) => `<tr><th scope="row">${name(r)}</th>${r.ratio.map((v, k) => cell(v,
      `${mlab(mon[k], k)}: ${v == null ? "no scored model that fits yet" : Math.round(v) + "% of the best open model"}${r.edge[k] ? ` · best that fits: ${short(r.edge[k][0])} (${r.edge[k][1]})` : ""}${r.open[k] ? ` · best open: ${short(r.open[k][0])} (${r.open[k][1]})` : ""}`)).join("")}</tr>`).join("")}</tbody>`;
    $("retro-prog").innerHTML = head + `<tbody>${R.rows.map((r) => `<tr><th scope="row">${name(r)}</th>${r.progress.map((v, k) => cell(v,
      `${mlab(mon[k], k)}: ${v == null ? "no scored model that fits yet" : Math.round(v) + "% of today's best that fits"}${r.edge[k] ? ` · ${short(r.edge[k][0])} (${r.edge[k][1]})` : ""}`)).join("")}</tr>`).join("")}</tbody>`;
    // monthly counts: new best that fits vs new best open
    const ne = mon.map(() => 0), no = mon.map(() => 0);
    for (const r of R.rows) { r.new_best_edge.forEach((k) => ne[k]++); r.new_best_open.forEach((k) => no[k]++); }
    const ymax = Math.max(...ne, ...no, 1);
    const xt = mon.map((d, k) => k).filter((k) => ["01", "07"].includes(mon[k].slice(5, 7)));
    const c = frame({ W: 640, H: 200, x: { lo: -0.6, hi: last + 0.6, ticks: xt, fmt: (k) => mlab(mon[k], k) }, y: { lo: 0, hi: ymax + 0.5, ticks: niceTicks(0, ymax, 3).filter((v) => Number.isInteger(v)) },
      xlab: "Month (release date on the Hub)", ylab: "Sub-area benchmarks", aria: "New best models per month: that fit 16 GB, and open models of any size" });
    const bw = (c.sx(1) - c.sx(0)) * 0.38;
    mon.forEach((d, k) => {
      if (ne[k]) el("title", {}, el("rect", { x: c.sx(k) - bw, y: c.sy(ne[k]), width: bw, height: c.sy(0) - c.sy(ne[k]), class: "bar-edge" }, c.svg), `${mlab(d, k)}: ${ne[k]} new best that fits`);
      if (no[k]) el("title", {}, el("rect", { x: c.sx(k), y: c.sy(no[k]), width: bw, height: c.sy(0) - c.sy(no[k]), class: "bar-open" }, c.svg), `${mlab(d, k)}: ${no[k]} new best open model`);
    });
    $("retro-bars").replaceChildren(c.svg);
    $("retro-method").textContent = R.method;
    $("retro-table").innerHTML = `<summary>Table: % of the best open model at five dates</summary><div class="table-wrap"><table><thead><tr><th>Sub-area</th><th>Benchmark</th>${[0, 6, 12, 18, last].map((k) => `<th>${esc(mlab(mon[k], k))}</th>`).join("")}<th>New best that fits, 2025</th><th>2026</th></tr></thead><tbody>${R.rows.map((r) =>
      `<tr><td>${esc(r.sub)}</td><td>${esc(r.label)}${r.under_review ? "*" : ""}${r.has_larger ? "" : " °"}</td>${[0, 6, 12, 18, last].map((k) => `<td class="num">${r.ratio[k] != null ? Math.round(r.ratio[k]) : "–"}</td>`).join("")}<td class="num">${r.new_best_edge.filter((k) => mon[k] > "2024-12-31" && mon[k] <= "2025-12-31").length}</td><td class="num">${r.new_best_edge.filter((k) => mon[k] > "2025-12-31").length}</td></tr>`).join("")}</tbody></table></div>
      <p class="small muted">° no larger model has a score on this benchmark, so the best model that fits is the best open model (100%). * benchmark match under review.</p>`;
  }

  const run = (file, fn, status) => json(file).then(fn).catch((e) => { const s = $(status); if (s) s.innerHTML = `<span class="error">Could not load ${esc(file)}: ${esc(e.message)}</span>`; });
  run("data/pareto.json", pareto, "par-status");
  run("data/family.json", family, "fam-status");
  run("data/retro.json", retro, "retro-status");
})();
