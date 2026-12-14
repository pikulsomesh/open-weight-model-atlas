// Edge-set counts by evidence level, shown on the atlas and Measured pages.
// Reads data/coverage.json (docs/reports/coverage.json, copied by the pages build; absent
// locally and for the sample data, in which case nothing is shown). Each level is counted
// on its own, so an unmeasured model is never called "evaluated".
(function () {
  "use strict";
  const box = document.getElementById("evidence");
  if (!box) return;
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const ev = (l) => `<span class="ev ${l.toLowerCase()}">${l}</span>`;
  fetch("data/coverage.json").then((r) => (r.ok ? r.json() : null)).then((cov) => {
    const e = cov?.edge_models_by_evidence;
    if (!e?.cataloged) return;
    const n = (k) => (e[k] ?? 0).toLocaleString("en-US");
    const item = (k, label, lvl) => `<li><strong>${n(k)}</strong> ${label}${lvl ? " " + ev(lvl) : ""}</li>`;
    const here = location.pathname.endsWith("measured.html");
    box.innerHTML = `<h2 class="sr-only">Coverage by evidence level</h2><ul>
      ${item("cataloged", "edge models cataloged (license, size, memory fit)")}
      ${item("quality_PUBLISHED", "with a published quality score", "PUBLISHED")}
      ${item("quality_MEASURED", "with quality measured by this project", "MEASURED")}
      ${item("speed_MEASURED", "with speed measured on a 4-core, 16 GB CPU runner", "MEASURED")}
      ${e.retention_MEASURED ? item("retention_MEASURED", "with quantization loss measured", "MEASURED") : ""}</ul>
      <p class="small muted">Edge models (run on a 4-core CPU with 16 GB of RAM), counted per evidence level, as of ${esc(String(cov.generated_at).slice(0, 10))}.
      Speed on other hardware and quality at unmeasured quantization levels are PREDICTED and marked so.${here ? "" : ' <a href="about.html#research">Read the research behind it</a>.'}</p>`;
    box.hidden = false;
  }).catch(() => {});
})();
