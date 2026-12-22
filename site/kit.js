// "What your device can run": per compute tier, the best model for each task that fits.
// Data: data/kits.json (tools/build_kits.py), data/meta.json (tiers, areas). URL: #tier=…&lic=…
(function () {
  "use strict";
  const CFG = window.ATLAS_CONFIG || {};
  const LIC = window.ATLAS_LIC;
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (e) => `<span class="ev ${esc(String(e || "predicted").toLowerCase())}">${esc(String(e || "PREDICTED").toUpperCase())}</span>`;
  const gb = (x) => (x == null ? "?" : x < 1 ? `${Math.round(x * 1024)} MB` : `${x.toFixed(1)} GB`);
  const params = (p) => (!p ? "" : p >= 1 ? `${p.toFixed(p >= 10 ? 0 : 1)}B` : `${Math.round(p * 1000)}M`);
  let K, META, subName = {}, areaOf = {};

  function readHash() { const h = new URLSearchParams(location.hash.slice(1)); return { tier: h.get("tier"), lic: h.get("lic") }; }

  function render() {
    const tier = $("tier").value, lic = $("lic").value;
    history.replaceState(null, "", `#tier=${tier}&lic=${lic}`);
    const t = META.tiers.find((x) => x.id === tier);
    $("tier-note").textContent = t ? `For example: ${window.ATLAS_DEVICE ? window.ATLAS_DEVICE.example(t) : t.representative}.` : "";
    const kit = K.kits[`${tier}|${lic}`];
    if (!kit) { $("kit-tables").innerHTML = '<p class="muted">No data for this device.</p>'; return; }
    const firsts = Object.values(kit.routes).map((c) => c[0]);
    const disk = firsts.reduce((a, c) => a + (c.disk || 0), 0);
    const peak = Math.max(0, ...firsts.map((c) => c.mem || 0));
    const measured = firsts.filter((c) => c.ev === "MEASURED").length;
    $("tiles").innerHTML = [
      [`${kit.covered} of ${kit.of}`, "tasks with a model that fits"],
      [kit.median_best != null ? `${kit.median_best}%` : "–", "median score of the best fitting model, as % of the best open model"],
      [gb(peak), "largest single model in memory (one loaded at a time)"],
      [gb(disk), `disk for one model per task · ${measured} of ${firsts.length} scores MEASURED`],
    ].map(([n, l]) => `<div class="tile"><div class="n">${esc(n)}</div><div class="l">${esc(l)}</div></div>`).join("");

    const byArea = {};
    for (const sub of K.sub_areas) (byArea[areaOf[sub].id] ||= []).push(sub);
    $("kit-tables").innerHTML = Object.entries(byArea).map(([aid, subs]) => {
      const rows = subs.filter((s) => kit.routes[s]).map((s) => {
        const [b, ...alts] = kit.routes[s];
        return `<tr><td class="task">${esc(subName[s])}</td>
          <td><a href="https://huggingface.co/${esc(b.m)}" target="_blank" rel="noopener">${esc(b.m.split("/").pop())}</a>
            <div class="small muted">${esc(b.m.split("/")[0])}${b.p ? " · " + params(b.p) : ""}${b.q && !/^(none|bf16|f32|fp16|f16)$/i.test(b.q) ? " · " + esc(b.q) : ""}${b.run === "llama.cpp" ? " · GGUF" : ""}</div></td>
          <td><span class="scorebar" aria-hidden="true"><span style="width:${Math.min(100, b.s)}%"></span></span>${b.s}% ${ev(b.ev)}</td>
          <td class="mem">${gb(b.mem)}</td>
          <td>${LIC ? LIC.badge(b.lic) : esc(b.lic)}</td>
          <td class="alt">${alts.map((a) => `${esc(a.m.split("/").pop())} <span>${a.s}%</span>`).join("<br>") || "–"}</td></tr>`;
      }).join("");
      if (!rows) return "";
      return `<h2>${esc(areaOf[subs[0]].name)}</h2><div class="table-wrap"><table class="kit">
        <thead><tr><th>Task</th><th>Best that fits</th><th>Quality vs best open model</th><th class="mem">Memory</th><th>License</th><th class="alt">Next best</th></tr></thead>
        <tbody>${rows}</tbody></table></div>`;
    }).join("");
    const miss = K.sub_areas.filter((s) => !kit.routes[s]);
    $("missing").innerHTML = miss.length ? `<h2>No fitting model with a score yet</h2><p class="small">${miss.map((s) => esc(subName[s])).join(" · ")}. Either nothing in the atlas fits this device for these tasks at 4 bits or more, or the models that fit have no score yet. See the <a href="index.html">atlas</a> for unscored models.</p>` : "";
    const repo = CFG.repoUrl ? `git clone ${CFG.repoUrl}.git\ncd ${CFG.repoUrl.split("/").pop()}\n` : "git clone <repository>\ncd <repository folder>\n";
    $("cmd").textContent = `${repo}./kit/atlas-local profile --tier ${tier} --license ${lic}\nATLAS_LOCAL_PROFILE=kit/profiles/auto.yaml ./kit/atlas-local up`;
    $("download").onclick = () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([JSON.stringify({ schema: "atlas-kit-profile/0.1", compute_tier: tier, license_filter: lic, atlas_snapshot: K.atlas_snapshot, routes: kit.routes }, null, 2)], { type: "application/json" }));
      a.download = `atlas-kit-${tier}-${lic}.json`; a.click();
    };
  }

  const DEV = window.ATLAS_DEVICE;
  const tierName = (id) => META.tiers.find((t) => t.id === id)?.name || id;
  function show() {
    // After confirming, the device and license stay changeable from the two menus.
    $("confirm").hidden = true; $("results").hidden = false; $("controls").hidden = false; $("tier-note").hidden = false;
    render();
  }
  // Step 1: show the guess, say what it is based on, and let the visitor confirm or pick another.
  function ask(g, def) {
    const ok = (id) => META.tiers.some((t) => t.id === id);
    const tier = ok(g.tier) ? g.tier : def;
    const alts = (g.alts || []).filter((a) => ok(a) && a !== tier);
    $("confirm").hidden = false; $("results").hidden = true; $("controls").hidden = true; $("tier-note").hidden = true;
    $("confirm").innerHTML = `<h2>Is this your device?</h2>
      <p class="guess">It looks like you are on ${esc(g.kind || "this kind of device")}: <strong>${esc(tierName(tier))}</strong>.</p>
      <p class="small muted">Based on what your browser shares${g.seen?.length ? ": " + esc(g.seen.join(", ")) : ""}. Websites cannot see exactly how much memory a device has, so please check.</p>
      <div class="confirm-actions">
        <button type="button" class="primary" data-pick="${esc(tier)}" id="dev-yes">Yes, show what fits</button>
        ${alts.map((a) => `<button type="button" data-pick="${esc(a)}">No, it is ${esc(tierName(a))}</button>`).join("")}
        <button type="button" class="link" id="dev-other">Pick another device</button>
      </div>`;
    $("confirm").onclick = (e) => {
      const b = e.target.closest("[data-pick]");
      if (b) { $("tier").value = b.dataset.pick; DEV?.save(b.dataset.pick); show(); return; }
      if (e.target.closest("#dev-other")) { $("tier").value = tier; show(); $("tier").focus(); }
    };
  }

  async function init() {
    [K, META] = await Promise.all(["data/kits.json", "data/meta.json"].map((u) => fetch(u).then((r) => r.json())));
    window.ATLAS_LABELS.apply(META);
    for (const a of META.areas) for (const s of a.sub_areas) { subName[s.id] = s.name; areaOf[s.id] = a; }
    const def = META.edge?.fit_tiers?.[0] || "cpu_4c_16g";
    $("tier").innerHTML = META.tiers.map((t) => `<option value="${esc(t.id)}">${esc(t.name)}</option>`).join("");
    const h = readHash();
    const known = (id) => id && META.tiers.some((t) => t.id === id);
    if (h.lic === "any") $("lic").value = "any";
    $("tier").onchange = () => { DEV?.save($("tier").value); show(); }; $("lic").onchange = render;
    // A shared link or an earlier confirmation goes straight to the list; otherwise guess and ask.
    const start = known(h.tier) ? h.tier : known(DEV?.saved()) ? DEV.saved() : null;
    if (start) { $("tier").value = start; show(); }
    else ask(DEV ? DEV.guess() : { tier: def, alts: [], seen: [] }, def);
    $("footer").insertAdjacentHTML("afterbegin", `Atlas snapshot ${esc(K.atlas_snapshot)}. `);
    if (CFG.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(CFG.repoUrl)}">Source code</a>.`);
  }
  init().catch((e) => { $("kit-tables").innerHTML = `<p class="error">Could not load the kit data: ${esc(e.message)}</p>`; });
})();
