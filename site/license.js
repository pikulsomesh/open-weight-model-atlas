// License tiers in plain language. Single source for every page (atlas, measured results,
// about). Tier meanings follow docs/project-knowledge/03_license_tiers.md (v0.2.0);
// quoted clauses and license names come from data/licenses.json (tools/build_site_meta.py, from the license audit).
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
    registration: "Register before commercial use",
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

  // What a condition asks of the person using the model.
  const DUTY = {
    attribution: "Pass on the license text and copyright notice whenever you share the model.",
    mau_cap: "Check your size first: above a set number of users or amount of revenue you need the publisher's written permission.",
    naming_restriction: "Show the credit or model name the license asks for.",
    aup: "Do not use it for anything on the license's banned-uses list, and hold your own users to that list.",
    maas_restriction: "Do not offer the model itself as a hosted service without checking the terms.",
    region_exclusion: "Check your country: the license gives no rights in some places.",
    output_use_restriction: "Do not use what it writes or draws to train or improve other models, except as the license allows.",
    copyleft_scope: "If you publish a changed version, publish it under this same license.",
    registration: "Register with the publisher before any commercial use. The basic commercial license is free.",
    non_commercial: "Keep it to non-commercial use, as the license defines it. Some licenses mean research only.",
  };
  const USE_ORDER = ["internal_tool", "saas", "on_device", "finetune_redistribute", "api_resale"];

  // The answer in one sentence.
  function verdict(r) {
    const u = r.license_use_cases || {}, work = u.internal_tool, sell = u.saas;
    const strings = (r.license_conditions || []).some((c) => c !== "attribution");
    if (r.license_tier === "E" || !work || work === "unclear") return "We can't tell you yet. Do not build a product on this model until you have read its license.";
    if (work === "prohibited" && sell === "prohibited") return "Not for business. You can study and test it, but not use it in a company or a product.";
    if (r.license_tier === "D") return "Mostly not for business. The license allows a few narrow commercial uses; read them below.";
    if (sell === "prohibited") return "You can use it inside your company, under conditions, but not in a service you offer to others.";
    if (r.license_tier === "A") return "You can use it at work, change it, and put it in products you sell.";
    if (r.license_tier === "B" && /^\* The model card says/.test(r.license_treatment_note || "")) return "Ask the publisher first. The license allows business use, but the publisher says the model is for research.";
    return strings ? "You can use it at work and in products you sell, if you follow the rules below." : "You can use it at work and in products you sell. Keep the credit to its makers.";
  }

  // Why a model has no answer yet (tier E).
  function openReason(r) {
    const id = String(r.license_id || "").toLowerCase();
    if (/unknown|unlicensed/.test(id) || !id) return "The publisher states no license. Without one, you have no permission to rely on, even though the files can be downloaded. Ask the publisher on the model's Hugging Face page.";
    if (id === "other") return "The publisher uses a license of its own that the atlas has not read yet. Read it on the model's Hugging Face page.";
    return "";
  }

  // Full license card for a record (details panel, model page). `L` = licenses.json or null while it loads.
  function card(r, L) {
    const t = TIERS[r.license_tier] ? r.license_tier : "E";
    const text = L?.licenses?.[String(r.license_id || "").toLowerCase()];
    const uses = r.license_use_cases || {}, notes = text?.notes || {}, clauses = text?.clauses || [];
    const useRows = t === "E" ? "" : USE_ORDER.filter((k) => uses[k]).map((k) => `<tr><td>${esc(USES[k])}</td><td class="use-${esc(uses[k])}">${esc(VERDICT[uses[k]] || uses[k])}${notes[k] ? `<div class="small muted">${esc(notes[k])}</div>` : ""}</td></tr>`).join("");
    const duties = t === "E" ? [] : (r.license_conditions || []).filter((c) => DUTY[c]);
    const name = text?.name || (/^licenseref-(unknown|unlicensed)/i.test(r.license_id || "") || !r.license_id ? "No license stated" : r.license_id === "other" ? "Custom license" : r.license_id);
    const hub = `https://huggingface.co/${String(r.model_id || "").split("/").map(encodeURIComponent).join("/")}`;
    const note = (r.license_treatment_note || "").replace(/^\*\s*/, "");
    const reason = t === "E" ? openReason(r) : "";
    return `<p>${badge(t, r.license_treatment_note, true)}</p>
      <p class="lic-verdict"><strong>${esc(verdict(r))}</strong></p>
      ${reason ? `<p class="small">${esc(reason)}</p>` : ""}
      ${note ? `<p class="small lic-why">${r.license_from ? "<strong>Why this differs from its label:</strong>" : "*"} ${esc(note)}</p>` : ""}
      ${useRows ? `<table class="small can-i"><thead><tr><th scope="col">Can I use it for…</th><th scope="col">Answer</th></tr></thead><tbody>${useRows}</tbody></table>` : ""}
      ${duties.length ? `<div class="small"><strong>What you have to do</strong><ul class="lic-duties">${duties.map((c) => `<li>${esc(DUTY[c])}</li>`).join("")}</ul></div>` : ""}
      ${clauses.length ? `<details class="small"><summary>What the license says, word for word</summary>${clauses.map((c) => `<blockquote class="clause"><span class="small muted">${esc(COND[c.type] || c.type)}</span><br>“${esc(c.clause)}”</blockquote>`).join("")}</details>` : ""}
      ${r.gated_access ? '<p class="small">Before you can download it, you must accept its terms on Hugging Face.</p>' : ""}
      <p class="small">License: ${text?.url ? `<a href="${esc(text.url)}" target="_blank" rel="noopener">${esc(name)}</a>` : esc(name)}. <a href="${esc(hub)}" target="_blank" rel="noopener">Model page on Hugging Face</a>.</p>
      <p class="small muted">Guidance, not legal advice: read the license itself before you rely on it. <a href="about.html#licenses">What the types mean</a>.</p>`;
  }

  // Guide for the About page: one block per tier.
  function guide() {
    return `<div class="lic-guide">${Object.entries(TIERS).map(([k, v]) => `<div class="lic-guide-row">
        <div>${badge(k, null, true)}</div>
        <div><p><strong>You can:</strong> ${esc(v.can)}</p><p><strong>Watch for:</strong> ${esc(v.watch)}</p><p class="small muted">Examples: ${esc(v.examples)}</p></div></div>`).join("")}</div>`;
  }

  window.ATLAS_LIC = { TIERS, USES, VERDICT, COND, USE_PRESETS, badge, tip, verdict, card, guide, load };
})();
