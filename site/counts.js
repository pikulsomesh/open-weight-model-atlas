// How many models the atlas has and what each count means. Reads data/counts.json, written by
// tools/atlas_counts.py during the site build (definitions live there, not here).
// Any element with data-count="<key>" on any page is filled with that total; an element with
// data-counts-ready is unhidden once the numbers are in.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const num = (n) => Number(n).toLocaleString("en-US");
  const box = document.getElementById("counts");

  function table(rows, cols, note) {
    return `<div class="table-wrap"><table class="small count-table"><thead><tr>${cols.map((c) => `<th scope="col"${c.n ? ' class="num"' : ""}>${esc(c.h)}</th>`).join("")}</tr></thead><tbody>${
      rows.map((r) => `<tr>${cols.map((c, i) => (i ? `<td class="num">${c.f ? c.f(r) : num(r[c.k])}</td>` : `<th scope="row">${c.f ? c.f(r) : esc(r[c.k])}</th>`)).join("")}</tr>`).join("")
    }</tbody></table></div>${note ? `<p class="small muted">${note}</p>` : ""}`;
  }
  const fold = (title, body) => `<details class="deep"><summary>${title}</summary>${body}</details>`;
  const N = (h, k, f) => ({ h, k, f, n: true });

  function render(c) {
    // Plain task and device names, as on the other pages (labels.js).
    window.ATLAS_LABELS?.apply({ areas: [{ sub_areas: c.tasks }], tiers: c.devices });
    const t = c.totals, max = c.funnel[0].models;
    const steps = c.funnel.map((s, i) => `<li><span class="step-n">${num(s.models)}</span>
      <span class="step-t">${i ? "of those " : ""}${esc(i ? s.step : "small models are listed")}
        <span class="step-bar" aria-hidden="true"><span style="width:${(100 * s.models / max).toFixed(1)}%"></span></span></span></li>`).join("");
    const file = (o) => Object.entries(o).map(([name, n]) => ({ name, n }));
    box.innerHTML = `
      <p>The atlas lists <strong>${num(t.models)} models</strong>: ${num(t.small_models)} small ones made for ordinary computers, and
        ${num(t.reference_models)} larger ones that only show how close the small ones get to the best.
        It also tracks <strong>${num(t.quantized_files)} quantized files</strong>, which are compressed versions of ${num(t.models_with_quantized_files)} of the small models.
        A model counts once, however many compressed files or tasks it has.${t.distinct_models == null ? "" : ` Without plain copies of the same model, ${num(t.distinct_models)} remain.`}</p>
      <h3>How many small models can you use?</h3>
      <p class="small muted">Each line keeps only models that passed every line above it.</p>
      <ol class="count-steps">${steps}</ol>
      <p class="small muted">A missing score or speed means nobody published one we can compare and we have not tested the model. It does not mean the model is bad.
        For ${num(t.memory_unknown)} small models we could not work out how much memory they need, so they are not counted as fitting.</p>
      ${fold("Counts by task", table(c.tasks, [
        { h: "Task", f: (r) => esc(r.name) + (r.score_borrowed_from ? " *" : "") }, N("Small models", "small_models"), N("Fit a 16 GB PC", "fit_pc16"),
        N("License tier A or B", "commercial_ab"), N("With a score", "scored"), N("Speed measured", "speed_measured")],
        "A model can be listed under several tasks, so the rows add up to more than the total. * has no test of its own; its scores are borrowed from chat."))}
      ${fold("Counts by device", table(c.devices, [
        { h: "Device", k: "name" }, N("Small models that fit", "fit"), N("Fit, license tier A or B", "fit_commercial_ab"), N("Fit, with a score", "fit_scored"), N("Scored at full size only", "fit_full_size_only")],
        "Scored at full size only: the original has a score, but nobody has measured how much quality is lost by the compressed version that fits. Fit is calculated from file size and working memory. Versions compressed below 3.5 bits are not counted, because they usually lose too much quality."))}
      ${c.larger_machines ? fold("Models that need a bigger machine", table(c.larger_machines.machines, [
        { h: "Machine", k: "name" }, N("Models", "models"), N("License tier A or B", "commercial_ab"), N("With a score", "scored")],
        `These do not fit a 16 GB PC but do fit the machine in the row. 32 GB machines also run what 24 GB machines of the same kind run, so the rows overlap. <a href="bigger.html">See these models</a>.`)) : ""}
      ${c.extra_tasks ? fold("Counts for the extra tasks", table(c.extra_tasks.tasks, [
        { h: "Task", k: "name" }, N("Found on Hugging Face", "open_models"), N("With a published score", "scored"), N("Of those, not in the atlas", "scored_not_in_atlas")],
        `Kept apart: none of these numbers are in the totals above. "Found" counts models above a minimum of downloads and likes. That page lists only the scored ones, ${num(c.extra_tasks.scored_models)} different models in all. <a href="tasks.html">See these tasks</a>.`)) : ""}
      ${fold("Counts by license", table(c.licenses, [
        { h: "License type", f: (r) => `${esc(r.name)} (${esc(r.tier)})` }, N("Small models", "small_models"), N("With a score", "scored"), N("All models", "all_models")],
        "Our reading of each license, not legal advice."))}
      ${c.kinds.length ? fold("Originals, fine-tunes and copies", table(c.kinds, [
        { h: "Kind", k: "name" }, N("Models", "models"), { h: "Meaning", f: (r) => `<span class="def">${esc(r.meaning)}</span>` }],
        "Based on what each publisher says and on comparing the model files. A copy is left out of the number without copies only when the model it copies is also listed.")) : ""}
      ${fold("Counts by size and age", table(c.sizes, [
        { h: "Size (parameters)", k: "size" }, N("Models", "models"), N("Small models", "small_models"), N("Small, with a score", "scored"), N("Small, speed measured", "speed_measured")],
        "Parameters are the numbers inside a model. B means billion.") + table(c.years, [
        { h: "Year added to Hugging Face", k: "year" }, N("Models", "models"), N("Small models", "small_models")]))}
      ${fold("Counts of quantized files", table(file(c.file_bits), [{ h: "Compression level (bits per number)", k: "name" }, N("Files", "n")]) +
        `<p class="small muted">We track at most one file per compression level and format for each model. Many more exist on Hugging Face.</p>`)}
      ${fold("What each count means", table(c.definitions.filter((d) => t[d.id] != null), [
        { h: "Count", k: "name" }, N("Number", "id", (d) => num(t[d.id])), { h: "Meaning", f: (d) => `<span class="def">${esc(d.meaning)}</span>` }],
        `Data built ${esc(c.generated_at.slice(0, 10))}. The same numbers, with the exact rules, are in <a href="data/counts.json">counts.json</a>.`))}`;
    box.hidden = false;
  }

  fetch("data/counts.json").then((r) => (r.ok ? r.json() : null)).then((c) => {
    if (!c) return;
    document.querySelectorAll("[data-count]").forEach((e) => { const v = c.totals[e.dataset.count]; if (v != null) e.textContent = num(v); });
    document.querySelectorAll("[data-counts-ready]").forEach((e) => (e.hidden = false));
    if (box) render(c);
    // Links to #coverage-sec open the folded section.
    const s = location.hash === "#coverage-sec" && document.getElementById("coverage-sec");
    if (s) { s.open = true; s.scrollIntoView(); }
  }).catch(() => { /* optional: pages work without counts */ });
})();
