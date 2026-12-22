// The Language filter of the Find a model page: which models their publisher says work in a language.
// Data: data/languages.json (tools/language_claims.py), loaded when the filter is first needed.
// Per model: l = listed in the model card's metadata, s = stated only in its text, t = tested in.
// l and s are claims by the publisher, so the page says so. app.js calls this through window.ATLAS_LANG.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let data = null, failed = false, loading = null;

  // Resolves to true when the language data is there. A failed load is tried again next time.
  function load() {
    if (data) return Promise.resolve(true);
    loading ||= fetch("data/languages.json")
      .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then((d) => { data = d; failed = false; return true; })
      .catch(() => { failed = true; return false; })
      .finally(() => { loading = null; });
    return loading;
  }
  const claims = (id) => { const m = data?.models[id]; return m ? [...(m.l || []), ...(m.s || [])] : []; };
  const name = (code) => data?.names[code] || code;
  const applies = (task) => !data?.not_applicable.includes(task);
  const on = (code, task) => !!(code && data && applies(task));

  // <option>s for the models of one task: the most common languages first, then all of them by name.
  function options(ids, chosen) {
    const n = {};
    for (const id of ids) for (const c of claims(id)) n[c] = (n[c] || 0) + 1;
    if (chosen && !n[chosen]) n[chosen] = 0;
    const opt = (c) => `<option value="${esc(c)}">${esc(name(c))} (${n[c]})</option>`;
    const all = Object.keys(n).sort((a, b) => name(a).localeCompare(name(b)));
    const top = [...all].sort((a, b) => n[b] - n[a]).slice(0, 10).filter((c) => n[c]);
    const groups = all.length <= 12 ? all.map(opt).join("")
      : `<optgroup label="Most common for this task">${top.map(opt).join("")}</optgroup><optgroup label="All languages">${all.filter((c) => !top.includes(c)).map(opt).join("")}</optgroup>`;
    return `<option value="">Any language</option>${groups}`;
  }

  // What the filter rests on. `models` = what the other filters leave, before the language filter.
  function note(code, models) {
    if (failed) return "The language list did not load, so the language filter is off. Reload the page to try again.";
    const silent = models.filter((m) => !claims(m.id).length).length;
    const results = models.filter((m) => claims(m.id).includes(code)).map((m) => data.models[m.id].t?.[code]).filter(Boolean);
    const tested = results.length, own = results.every((x) => x === "card") ? " reported by the publisher" : "";
    return `Shown because the publisher says the model works in ${esc(name(code))}. `
      + (tested ? `${tested} of these ${tested === 1 ? "has" : "have"} a test result in ${esc(name(code))}${own}; for the rest it is a claim we have not checked. ` : "This is a claim we have not checked. ")
      + (silent ? `${silent.toLocaleString("en-US")} model${silent === 1 ? " that says" : "s that say"} nothing about languages ${silent === 1 ? "is" : "are"} left out. ` : "")
      + (code === "en" ? "" : `Quality scores come mostly from English tests, so the order can be different in ${esc(name(code))}.`);
  }
  window.ATLAS_LANG = { load, claims, name, on, applies, options, note, ready: () => !!data, failed: () => failed };
})();
