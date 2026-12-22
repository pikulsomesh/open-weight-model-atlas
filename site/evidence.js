// How many small models carry each kind of evidence, on the Measured page. Reads data/counts.json
// (tools/atlas_counts.py, written by the site build; nothing is shown without it).
(function () {
  "use strict";
  const box = document.getElementById("evidence");
  if (!box) return;
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (l) => `<span class="ev ${l.toLowerCase()}">${l}</span>`;
  fetch("data/counts.json").then((r) => (r.ok ? r.json() : null)).then((c) => {
    if (!c) return;
    const t = c.totals, n = (k) => t[k].toLocaleString("en-US");
    const item = (k, label, lvl) => `<li><strong>${n(k)}</strong> ${label}${lvl ? " " + ev(lvl) : ""}</li>`;
    box.innerHTML = `<ul>
      ${item("small_models", "small models listed")}
      ${item("scored_published", "with a quality score published by others", "PUBLISHED")}
      ${item("scored_measured", "with a quality score we measured", "MEASURED")}
      ${item("speed_measured", "with a speed we measured", "MEASURED")}
      ${t.retention_measured ? item("retention_measured", "where we measured the quality lost to compression", "MEASURED") : ""}</ul>
      <p class="small muted">Each number counts models, not files, as of ${esc(c.generated_at.slice(0, 10))}.
      We timed ${n("speed_measured_entries")} versions of the ${n("speed_measured")} models, because one model can have several compressed versions.
      <a href="about.html#coverage-sec">See what each count means</a>.</p>`;
    box.hidden = false;
  }).catch(() => {});
})();
