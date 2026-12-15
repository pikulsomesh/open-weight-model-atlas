// License tiers in plain language. Single source for every page (atlas, measured results,
// about). Tier meanings follow docs/project-knowledge/03_license_tiers.md (v0.2.0);
// quoted clauses come from data/licenses.json (tools/build_site_meta.py, from the license audit).
// Guidance, not legal advice.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  // icon = second cue next to colour; short = matrix rows and filters; name = headings.
  const TIERS = {
    A: { icon: "✓", short: "Commercial OK", name: "Open, commercial use OK",
      can: "Use it, change it, ship it in a product and sell it.",
      watch: "Keep the license and copyright notice with the weights. Apache-2.0 also asks you to keep the NOTICE file.",
      examples: "MIT, Apache-2.0, BSD, CC0" },
    B: { icon: "!", short: "Commercial, conditions", name: "Commercial use with conditions",
      can: "Commercial use is allowed if you meet extra terms.",
      watch: "Typical terms: a cap on users or revenue, a required name or \"built with\" credit, a list of banned uses, limits on hosting the model as a service, excluded regions, or a ban on using outputs to train other models.",
      examples: "Llama and Gemma community licenses, OpenRAIL, CC BY 4.0 (strict reading)" },
    C: { icon: "↻", short: "Share-alike", name: "Share-alike (copyleft)",
      can: "Commercial use is allowed.",
      watch: "If you publish a fine-tune, merge or quantization, it must carry the same license. Some (AGPL) also reach software that serves the model over a network.",
      examples: "GPL-3.0, AGPL-3.0, CC BY-SA" },
    D: { icon: "✗", short: "Non-commercial", name: "Research or non-commercial only",
      can: "Research, evaluation and personal experiments.",
      watch: "No commercial use. Internal business use usually counts as commercial.",
      examples: "CC BY-NC, research-only licenses" },
    E: { icon: "?", short: "Not reviewed", name: "Not yet reviewed",
      can: "Unknown until the license is checked.",
      watch: "The license is missing, contradictory or a custom text the atlas has not audited yet. Treat it as off-limits for a product until you read it yourself.",
      examples: "Hugging Face tag \"other\" or no license" },
  };
  const USES = {
    internal_tool: "Internal tool for your own staff",
    saas: "Inside a product or web service you run",
    on_device: "Shipped inside an app on users' devices",
    finetune_redistribute: "Fine-tune or quantize it and publish the result",
    api_resale: "Sell access to the model as an API",
  };
  const VERDICT = { allowed: "Yes", conditional: "Yes, with conditions", prohibited: "No", unclear: "Unclear" };
  const COND = {
    attribution: "Keep the license notice", mau_cap: "User or revenue cap", naming_restriction: "Naming or credit rule",
    aup: "Banned-uses list", maas_restriction: "Limits on hosting as a service", region_exclusion: "Excluded regions",
    output_use_restriction: "Limits on using outputs", copyleft_scope: "Share-alike", non_commercial: "Non-commercial only",
  };
  // Use filter presets: what a visitor wants to do, mapped to tiers.
  const USE_PRESETS = [
    { id: "any", label: "Anything, show every license", hint: "Includes licenses not reviewed yet", tiers: "ABCDE" },
    { id: "research", label: "Personal use or research", hint: "License types A to D", tiers: "ABCD" },
    { id: "commercial", label: "A product I sell", hint: "License types A, B and C", tiers: "ABC" },
    { id: "commercial_ab", label: "A product, no share-alike terms", hint: "Commercially usable (license tier A or B)", tiers: "AB" },
    { id: "permissive", label: "No strings attached", hint: "License type A only", tiers: "A" },
  ];

  const tip = (t, note) => `Tier ${t}: ${TIERS[t]?.name || "unknown"}. ${TIERS[t]?.can || ""}${note ? " " + note.replace(/^\*\s*/, "* ") : ""} Guidance, not legal advice.`;
  // Compact badge: icon + short name, letter kept as a code. `long` uses the full name.
  function badge(t, note, long) {
    const k = TIERS[t] ? t : "E";
    const label = long ? TIERS[k].name : TIERS[k].short;
    return `<span class="lic lic-${k}" title="${esc(tip(k, note))}"><span aria-hidden="true">${TIERS[k].icon}</span> ${esc(label)}${note ? "*" : ""} <span class="lic-code">${k}</span></span>`;
  }

  let cache = null;
  const load = () => (cache ||= fetch(new URL("data/licenses.json", document.baseURI)).then((r) => (r.ok ? r.json() : null)).catch(() => null));

  // Full license card for a record (detail panel). `L` = licenses.json or null.
  function card(r, L) {
    const t = TIERS[r.license_tier] ? r.license_tier : "E";
    const fam = L?.families?.[r.family];
    const famMatches = fam && String(fam.license_id).toLowerCase() === String(r.license_id).toLowerCase();
    const shared = !famMatches && L?.by_license?.[String(r.license_id || "").toLowerCase()];
    const src = famMatches ? fam : shared || null;
    const uses = r.license_use_cases || {};
    const notes = (famMatches && fam.use_case_notes) || {};
    const useRows = Object.keys(USES).filter((k) => uses[k]).map((k) => `<tr><td>${esc(USES[k])}</td><td class="use-${esc(uses[k])}">${esc(VERDICT[uses[k]] || uses[k])}${notes[k] ? `<div class="small muted">${esc(notes[k])}</div>` : ""}</td></tr>`).join("");
    const clauses = (src?.clauses || []).map((c) => `<blockquote class="clause"><span class="small muted">${esc(COND[c.type] || c.type)}</span><br>“${esc(c.clause)}”</blockquote>`).join("");
    const name = src?.license_name || r.license_id || "No license given";
    const url = src?.license_url;
    return `<p>${badge(t, r.license_treatment_note, true)}</p>
      <p class="small"><strong>${url ? `<a href="${esc(url)}" target="_blank" rel="noopener">${esc(name)}</a>` : esc(name)}</strong>. ${esc(TIERS[t].can)} ${esc(TIERS[t].watch)}</p>
      <p class="small muted">How this tier was set: ${esc(({ curated: "hand-audited from the license text", rule: "mapped by rule from the license tag on Hugging Face (not read by hand)", default_e: "no readable license, so held at tier E" })[r.license_decision] || "not recorded")}.</p>
      ${r.license_conditions?.length ? `<p class="small">Conditions: ${r.license_conditions.map((x) => esc(COND[x] || x.replace(/_/g, " "))).join(" · ")}</p>` : ""}
      ${r.license_treatment_note ? `<p class="small">* How the atlas treats this: ${esc(r.license_treatment_note.replace(/^\*\s*/, ""))}</p>` : ""}
      ${useRows ? `<table class="small can-i"><thead><tr><th>Can I use it for…</th><th></th></tr></thead><tbody>${useRows}</tbody></table>` : ""}
      ${clauses ? `<details class="small"><summary>The clause${src.clauses.length > 1 ? "s" : ""} that set${src.clauses.length > 1 ? "" : "s"} this tier</summary>${clauses}${shared ? `<p class="small muted">Quoted from the ${esc(name)} text as audited for ${esc(shared.from_family)}.</p>` : ""}</details>` : ""}
      ${r.gated_access ? '<p class="small">Gated download: you must accept the terms on Hugging Face first.</p>' : ""}
      <p class="small muted">Guidance, not legal advice: read the license itself before you rely on it. <a href="about.html#licenses">What the tiers mean</a>.</p>`;
  }

  // Guide for the About page: one block per tier.
  function guide() {
    return `<div class="lic-guide">${Object.entries(TIERS).map(([k, v]) => `<div class="lic-guide-row">
        <div>${badge(k, null, true)}</div>
        <div><p><strong>You can:</strong> ${esc(v.can)}</p><p><strong>Watch for:</strong> ${esc(v.watch)}</p><p class="small muted">Examples: ${esc(v.examples)}</p></div></div>`).join("")}</div>`;
  }

  window.ATLAS_LIC = { TIERS, USES, VERDICT, COND, USE_PRESETS, badge, tip, card, guide, load };
})();
