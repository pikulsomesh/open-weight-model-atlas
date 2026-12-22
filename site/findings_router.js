// Findings page, router section: one 16 GB machine, many small models loaded on demand.
// Data: data/router.json (tools/build_router_findings.py copies bench/hotswap results). No numbers here.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  if (!$("router")) return;
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const pct = (v) => (v == null ? "–" : Math.round(100 * v) + "%");
  const NS = "http://www.w3.org/2000/svg";
  const el = (tag, attrs, parent, text) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v); if (text != null) e.textContent = text; if (parent) parent.appendChild(e); return e; };
  const MEM_LABEL = { none: "No handoff", last: "Last turn only", packet: "Session packet", full: "Full transcript" };
  const POL_LABEL = { "cold+none": "Unload after every turn", "lru1+none": "Keep the last model", "cost+none": "Cost-aware residency",
    "cost+warm": "Cost-aware + warm cache", "cost+preload": "Cost-aware + preload next" };
  const MODEL_LABEL = { sd_turbo: "SD-Turbo (image)", qwen25_1p5b_planner: "Qwen2.5-1.5B (LLM planner)", qwen3_4b: "Qwen3-4B (chat)",
    qwen25_coder_7b: "Qwen2.5-Coder-7B (code)", internvl3_2b: "InternVL3-2B (vision)", qwen3_asr_0p6b: "Qwen3-ASR-0.6B (speech in)",
    kokoro_82m: "Kokoro-82M (speech out)", ltx_te: "LTX-Video text encoder", ltx_dit: "LTX-Video denoiser" };

  // Horizontal bars with optional 95% CI whiskers; value printed at the bar end.
  function hbars(rows, { max, fmt, aria, cls = "bar-edge" }) {
    // Phones: a narrower drawing with each label above its bar, so the text stays readable.
    const N = window.matchMedia("(max-width: 640px)").matches, lift = N ? 16 : 0;
    const W = N ? 380 : 640, rh = N ? 44 : 30, P = { l: N ? 2 : 190, r: 70, t: 6, b: 6 }, H = P.t + P.b + rows.length * rh;
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": aria, class: "fchart" });
    const sx = (v) => P.l + (v / max) * (W - P.l - P.r);
    rows.forEach((r, i) => {
      const y = P.t + i * rh + lift, bh = rh - lift;
      if (N) el("text", { x: P.l, y: y + 2, class: "tick rowlab" }, svg, r.label);
      else el("text", { x: P.l - 8, y: y + bh / 2 + 4, "text-anchor": "end", class: "tick rowlab" }, svg, r.label);
      const b = el("rect", { x: P.l, y: y + 6, width: Math.max(1, sx(r.v) - P.l), height: bh - 12, class: r.cls || cls }, svg);
      el("title", {}, b, r.title || `${r.label}: ${fmt(r.v)}`);
      let end = sx(r.v);
      if (r.ci) { el("path", { d: `M${sx(r.ci[0])},${y + bh / 2}H${sx(r.ci[1])}M${sx(r.ci[0])},${y + 9}V${y + bh - 9}M${sx(r.ci[1])},${y + 9}V${y + bh - 9}`, class: "whisker" }, svg); end = Math.max(end, sx(r.ci[1])); }
      el("text", { x: end + 6, y: y + bh / 2 + 4, class: "tick vlab" }, svg, fmt(r.v));
    });
    return svg;
  }

  function render(R) {
    const C = Object.fromEntries(R.configs.map((c) => [c.name, c]));
    const cfg = (pol, mem = "packet", plan = "rules") => C[`${pol} / mem=${mem} / plan=${plan}`];
    const mem = ["none", "last", "packet", "full"].map((m) => ({ m, c: cfg("cost+warm", m) })).filter((x) => x.c);
    const pols = ["cold+none", "lru1+none", "cost+none", "cost+preload"].map((p) => ({ p, c: cfg(p) })).filter((x) => x.c);
    const cold = cfg("cold+none"), best = pols.reduce((a, b) => (b.c.n_loads < a.c.n_loads ? b : a), pols[0]);
    const pk = cfg("cost+warm", "packet"), none = cfg("cost+warm", "none"), last = cfg("cost+warm", "last");
    const pt = R.planner_test, rules = pt.planners.rules, llm = pt.planners.llm;
    const nModels = new Set(Object.keys(R.profile).filter((k) => !/planner/.test(k)).map((k) => k.replace(/^ltx_.*/, "ltx"))).size; // LTX encoder + denoiser = one model
    const T = [];
    if (pk && none) T.push([`${pct(pk.probe)} vs ${pct(none.probe)}`, `of facts from earlier turns still recalled after models swap, with a session packet handed to each new model, against no handoff (${last ? pct(last.probe) + " with only the last turn; " : ""}${pk.probe_n} sessions)`]);
    if (cold && best) T.push([`${cold.n_loads} → ${best.c.n_loads}`, `model loads over ${cold.sessions} sessions: unloading after every turn against ${POL_LABEL[best.p].toLowerCase()}`]);
    if (rules && llm) T.push([`${pct(llm.exact)} vs ${pct(rules.exact)}`, `of multi-step requests planned exactly right on a held-out test (m&m's, ${pt.n} requests): a 1.5B LLM planner against keyword rules`]);
    T.push([`${nModels} models`, "for chat, code, vision, speech in and out, images and video, each loaded on demand within 16 GB while only the planner stays in memory"]);
    $("rt-tiles").innerHTML = T.map(([n, l]) => `<div class="tile"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");

    $("rt-mem-chart").replaceChildren(hbars(mem.map(({ m, c }) => ({ label: MEM_LABEL[m] || m, v: c.probe, ci: c.probe_ci, cls: m === "packet" ? "bar-edge" : "bar-gray",
      title: `${MEM_LABEL[m]}: ${pct(c.probe)} of probes answered (95% CI ${pct(c.probe_ci[0])}–${pct(c.probe_ci[1])}, n=${c.probe_n})` })),
      { max: 1, fmt: pct, aria: "Recall of earlier facts after model swaps, by handoff strategy" }));
    const maxL = Math.max(...pols.map((x) => x.c.n_loads));
    $("rt-load-chart").replaceChildren(hbars(pols.map(({ p, c }) => ({ label: POL_LABEL[p] || p, v: c.n_loads, cls: p === best.p ? "bar-edge" : "bar-gray",
      title: `${POL_LABEL[p]}: ${c.n_loads} loads, ${pct(c.hit_rate)} of steps found their model already in memory` })),
      { max: maxL * 1.05, fmt: (v) => String(v), aria: "Model loads over all sessions, by residency policy" }));

    // simulation: total session time against RAM budget, per policy (prefetch = warm), from measured swap costs
    const rows = R.sim.rows.filter((r) => r.prefetch === "warm");
    if (rows.length) {
      const pol = [...new Set(rows.map((r) => r.policy))];
      const bud = [...new Set(rows.map((r) => r.budget_gb))].sort((a, b) => a - b);
      const SIMPOL = { cold: "Unload every turn", lru1: "Keep last", lru: "LRU", group: "Group slots", cost: "Cost-aware", belady: "Oracle (knows the future)" };
      const head = `<thead><tr><th>Policy (warm cache)</th>${bud.map((b) => `<th class="num">${b} GB</th>`).join("")}</tr></thead>`;
      const body = pol.map((p) => `<tr><th scope="row">${esc(SIMPOL[p] || p)}</th>${bud.map((b) => { const x = rows.find((r) => r.policy === p && r.budget_gb === b);
        return `<td class="num" title="${x ? `${x.n_loads} loads, ${x.failed_steps} steps that could not run` : ""}">${x ? (x.failed_steps ? `<span class="muted">${x.failed_steps} fail</span>` : Math.round(x.total_s / 60) + " min") : "–"}</td>`; }).join("")}</tr>`).join("");
      $("rt-sim").innerHTML = head + `<tbody>${body}</tbody>`;
    }
    $("rt-models").innerHTML = `<thead><tr><th>Model</th><th class="num">Memory</th><th class="num">Load from disk</th><th class="num">Load, cached</th><th class="num">One request</th></tr></thead><tbody>${Object.entries(R.profile).map(([k, v]) =>
      `<tr><td>${esc(MODEL_LABEL[k] || k)}</td><td class="num">${v.mem_gb} GB</td><td class="num">${v.load_cold_s} s</td><td class="num">${v.load_warm_s} s</td><td class="num">${v.run_s} s</td></tr>`).join("")}</tbody>`;
    $("rt-configs").innerHTML = `<summary>Table: every configuration in the run</summary><div class="table-wrap"><table><thead><tr><th>Residency</th><th>Handoff</th><th>Planner</th>
      <th class="num">Recall (95% CI)</th><th class="num">Routes exact</th><th class="num">Loads</th><th class="num">Already loaded</th><th class="num">Peak memory</th></tr></thead><tbody>${R.configs.map((c) =>
      `<tr><td>${esc(POL_LABEL[c.policy] || c.policy)}</td><td>${esc(MEM_LABEL[c.memory] || c.memory)}</td><td>${c.planner === "llm" ? "1.5B LLM" : "Rules"}</td>
      <td class="num">${pct(c.probe)} <span class="muted">(${pct(c.probe_ci[0])}–${pct(c.probe_ci[1])})</span></td><td class="num">${pct(c.route_exact)}</td><td class="num">${c.n_loads}</td>
      <td class="num">${pct(c.hit_rate)}</td><td class="num">${c.peak_rss_gb} GB</td></tr>`).join("")}</tbody></table></div>
      <p class="small muted">“Routes exact” on these sessions is for reference only: they were used to build the rule planner. Peak memory is the whole process tree's resident set, including memory-mapped weights the system can drop.</p>`;
    $("rt-planner").innerHTML = `<thead><tr><th>Planner</th><th class="num">Exact plan (95% CI)</th><th class="num">Tool F1</th><th class="num">1 step</th><th class="num">2 steps</th><th class="num">3 steps</th><th class="num">Median time</th></tr></thead><tbody>${[["rules", "Keyword rules"], ["embed", "Embedding similarity"], ["llm", "1.5B LLM (Qwen2.5)"]].filter(([k]) => pt.planners[k]).map(([k, n]) => { const p = pt.planners[k];
      return `<tr><th scope="row">${n}</th><td class="num">${pct(p.exact)} <span class="muted">(${pct(p.exact_ci[0])}–${pct(p.exact_ci[1])})</span></td><td class="num">${(p.tool_f1).toFixed(2)}</td>${["1", "2", "3"].map((l) => `<td class="num">${pct(p.by_len[l])}</td>`).join("")}<td class="num">${p.median_ms >= 1000 ? (p.median_ms / 1000).toFixed(1) + " s" : p.median_ms.toFixed(1) + " ms"}</td></tr>`; }).join("")}</tbody>`;
    $("rt-caveats").innerHTML = R.caveats.map((c) => `<li>${esc(c)}</li>`).join("");
    $("rt-status").textContent = `Benchmark run ${R.run.replace("run", "")} on GitHub-hosted 4-core, 16 GB runners (${R.machines.length} CPU types). All numbers MEASURED.`;
  }
  fetch("data/router.json").then((r) => { if (!r.ok) throw new Error("data/router.json " + r.status); return r.json(); }).then(render)
    .catch((e) => { $("rt-status").innerHTML = `<span class="error">Could not load the router results: ${esc(e.message)}</span>`; });
})();
