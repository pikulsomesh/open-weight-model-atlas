// What's new page. Reads data/changes/index.json (one summary per week) and, when a week is
// opened, data/changes/week-<Monday>.json (its full lists). Both are built by tools/atlas_changes.py.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const LIC = window.ATLAS_LIC;
  const n = (x) => x.toLocaleString("en-US");
  const count = (x, one, many) => `${n(x)} ${x === 1 ? one : many || one + "s"}`;
  const fmtParams = (p) => (!p ? "unknown" : p >= 1e9 ? (p / 1e9).toFixed(p >= 1e10 ? 0 : 1) + "B" : p >= 1e6 ? Math.round(p / 1e6) + "M" : Math.round(p / 1e3) + "K");
  const day = (iso, opt) => new Date(iso.slice(0, 10) + "T00:00:00Z").toLocaleDateString("en-GB", { timeZone: "UTC", day: "numeric", month: "long", ...opt });
  const ev = (l) => (l ? ` <span class="ev ${l.toLowerCase()}">${esc(l)}</span>` : "");
  const WHY = {
    new: "New to the atlas",
    first: "First model with a score on this device",
    gone: "The earlier pick was removed",
    rescored: "Scores or speeds were updated",
    fix: "The atlas corrected its own data",
  };
  const KIND = { live: ["daily update"], full: ["weekly rebuild"], fix: ["data correction"] };
  let D;

  // The model's own page here; models that have since left the atlas link to Hugging Face.
  const model = (id) => {
    const at = D.missing.includes(id) ? `href="https://huggingface.co/${esc(id)}" target="_blank" rel="noopener"` : `href="model.html?id=${esc(encodeURIComponent(id).replace(/%2F/g, "/"))}"`;
    return `<a ${at} title="${esc(id)}">${esc(id.split("/").pop())}</a>`;
  };
  const org = (id) => `<div class="small muted">by ${esc(id.split("/")[0])}</div>`;
  const task = (id) => esc(D.names.tasks[id] || id);
  const table = (heads, rows) => `<table><thead><tr>${heads.map((h) => `<th scope="col">${h}</th>`).join("")}</tr></thead><tbody>${
    rows.map((r) => `<tr>${r.map((c, i) => `<td data-label="${heads[i]}"><div>${c}</div></td>`).join("")}</tr>`).join("")}</tbody></table>`;

  function devices(p) {
    const link = (d) => `<a href="index.html#task=${esc(p.task)}&amp;hw=${esc(d)}">${esc(D.names.devices[d] || d)}</a>`;
    if (p.devices.length === 1) return link(p.devices[0]);
    return `<details class="devs"><summary>${count(p.devices.length, "device type")}</summary><ul>${p.devices.map((d) => `<li>${link(d)}</li>`).join("")}</ul></details>`;
  }
  const scored = (x) => (x ? `${model(x[0])} ${Math.round(x[1])}%${ev(x[2])}` : '<span class="muted">none</span>');
  const picksTable = (rows) => table(["Task", "Best pick now", "Before", "Device", "Why"], rows.map((p) => [
    task(p.task) + (p.also ? `<div class="small muted">also ${p.also.map(task).join(", ")}</div>` : ""),
    p.now ? `<span class="pick-now">${scored(p.now)}</span>` : '<span class="muted">No model with a score fits</span>',
    scored(p.before), devices(p), WHY[p.why]]));

  const modelsTable = (rows) => table(["Model", "Task", "Size", "Released", "License"], rows.map((m) => [
    model(m.id) + (m.top ? ` <span class="tag">${m.top === 1 ? "best pick" : "top 3"}</span>` : "") + org(m.id),
    task(m.task), fmtParams(m.params), m.released ? day(m.released, { month: "short", year: "numeric" }) : "unknown", LIC.badge(m.tier)]));

  function picksHtml(w) {
    const rest = w.picks_commercial.length
      ? `<details class="more"><summary>Best picks for commercial use also changed in ${count(w.picks_commercial.length, "place")}</summary>
         <p class="small muted">The best model whose license allows commercial use (license type A or B), where it differs from the table above.</p>${picksTable(w.picks_commercial)}</details>` : "";
    const refs = w.references.length
      ? `<details class="more"><summary>The best open model of any size changed in ${count(w.references.length, "task")}</summary>
         <p class="small muted">Scores are a share of this model's score, so every score in the task moved with it.</p>${
        table(["Task", "Now", "Before"], w.references.map((r) => [task(r.task), model(r.after), model(r.before)]))}</details>` : "";
    // One row per task (the change on the most devices comes first in the data); the rest on demand.
    const main = w.picks.filter((x, i) => w.picks.findIndex((y) => y.task === x.task) === i);
    const all = main.length < w.picks.length
      ? `<details class="more"><summary>See all ${n(w.picks.length)} changes, device by device</summary>${picksTable(w.picks)}</details>` : "";
    const fixed = w.picks.filter((x) => x.why === "fix").length > w.picks.length / 2
      ? "<p>Most of these changed because the atlas corrected its own data, not because a new model came out.</p>" : "";
    const top = w.picks.length
      ? `<p class="small muted">The top model for a task on a device. The score is a share of the best open model's score for that task. This table counts models of every license, also those the atlas has not checked yet. Find a model leaves the unchecked ones out at first, so its best pick can differ.${all ? " One change per task is shown, the one on the most devices." : ""}</p>${fixed}${picksTable(main)}${all}`
      : `<p>No best pick changed. Models released days ago usually have no benchmark score yet, and a model needs one to become a best pick.</p>`;
    return `<h3>New best picks</h3>${top}${rest}${refs}`;
  }

  function modelsHtml(w) {
    const c = w.counts;
    const older = c.added - c.added_fresh;
    if (!c.added && !c.added_reference) return "<h3>New models</h3><p>No models were added.</p>";
    return `<h3>New models</h3>
      <p>${count(c.added, "small model")} added${c.added ? `: ${older ? n(c.added_fresh) : "all"} released in the ${D.fresh_days} days before${older ? `, and ${n(older)} older ${older === 1 ? "one" : "ones"} the atlas did not have yet` : ""}` : ""}.
      ${c.added_reference ? `Also ${count(c.added_reference, "larger model")}, kept only for comparison.` : ""}</p>
      ${w.highlights.length ? modelsTable(w.highlights) : ""}<div data-full="models"></div>`;
  }

  function licenseHtml(w) {
    const c = w.counts;
    if (!c.licenses) return "";
    const why = c.license_by_fix === c.licenses ? "The cause was a correction to the atlas's own license records, not new terms from the publisher."
      : c.license_by_fix ? `For ${n(c.license_by_fix)} of them the atlas corrected its own license records.` : "";
    return `<h3>License changes</h3><p>The license record changed for ${count(c.licenses, "model")}. ${why}</p><div data-full="licenses"></div>`;
  }

  function weekHtml(w, open) {
    const c = w.counts, today = new Date().toISOString().slice(0, 10);
    const sameMonth = w.start.slice(0, 7) === w.end.slice(0, 7);
    const range = `${day(w.start, sameMonth ? { month: undefined } : {})} to ${day(w.end, { year: "numeric" })}`;
    const nt = new Set(w.picks.map((p) => p.task)).size;
    const kinds = Object.keys(KIND).map((k) => [k, w.builds.filter((b) => b.kind === k).length]).filter((x) => x[1]);
    return `<details class="q-section week" id="week-${w.start}" data-week="${w.start}"${open ? " open" : ""}>
      <summary><h2>${today <= w.end ? `This week so far (${range})` : `Week of ${range}`}</h2>
        <span class="q-sub">${count(c.added, "small model")} added · ${nt ? `best pick changed in ${count(nt, "task")}` : "no best pick changed"}${c.licenses ? ` · ${count(c.licenses, "license change")}` : ""}</span></summary>
      ${picksHtml(w)}${modelsHtml(w)}${licenseHtml(w)}<div data-full="removed"></div>
      <p class="small muted">From ${kinds.map(([k, x]) => count(x, KIND[k][0])).join(", ").replace(/, ([^,]*)$/, " and $1")}. After the last one the atlas had
        ${n(w.totals.edge)} small models and ${n(w.totals.reference)} larger ones for comparison.</p></details>`;
  }

  // Full lists, fetched once when the week is opened; the tables are drawn when their list is opened.
  async function fill(box) {
    if (box.dataset.filled) return;
    box.dataset.filled = "1";
    let f;
    try { f = await getJson(`data/changes/week-${box.dataset.week}.json`); }
    catch { delete box.dataset.filled; return; }
    const w = D.weeks.find((x) => x.start === box.dataset.week);
    const slot = (name) => box.querySelector(`[data-full="${name}"]`);
    const lazy = (el, label, draw) => {
      if (!el) return;
      const d = document.createElement("details");
      d.className = "more"; d.innerHTML = `<summary>${label}</summary>`;
      d.addEventListener("toggle", () => { if (d.open && !d.dataset.drawn) { d.dataset.drawn = "1"; d.insertAdjacentHTML("beforeend", draw()); } });
      el.append(d);
    };
    if (f.added.length > w.highlights.length) lazy(slot("models"), `See all ${n(f.added.length)} small models`, () => modelsTable(f.added));
    if (f.added_reference.length) lazy(slot("models"), `See the ${count(f.added_reference.length, "larger model")}`, () => modelsTable(f.added_reference));
    if (f.licenses.length) lazy(slot("licenses"), `See ${f.licenses.length === 1 ? "the model" : `all ${n(f.licenses.length)} models`}`, () =>
      table(["Model", "Now", "Before"], f.licenses.map((l) => [model(l.id) + org(l.id), lic(l.after), lic(l.before)])));
    if (f.removed.length) lazy(slot("removed"), `${count(f.removed.length, "model")} removed`, () =>
      `<p class="small muted">${w.removed_by_fix === f.removed.length ? "Removed by a correction to the atlas's data." : "No longer on Hugging Face, renamed, or outside what the atlas covers."}</p>`
      + table(["Model", "Task"], f.removed.map((m) => [model(m.id) + org(m.id), task(m.task)])));
  }
  const lic = ([tier, id]) => `${LIC.badge(tier)}<div class="small muted">${esc(id || "no license listed")}</div>`;

  async function getJson(url) { const r = await fetch(url); if (!r.ok) throw new Error(url + " " + r.status); return r.json(); }

  async function init() {
    try { D = await getJson("data/changes/index.json"); }
    catch { $("weeks").innerHTML = '<p class="muted">The change history could not be loaded. Please try again later.</p>'; return; }
    $("follow").hidden = !D.feed;
    const target = location.hash.slice(1);
    $("weeks").innerHTML = D.weeks.map((w, i) => weekHtml(w, i === 0 || target === `week-${w.start}`)).join("") || '<p class="muted">Nothing recorded yet.</p>';
    $("since").textContent = `Changes are recorded since ${day(D.since, { year: "numeric" })}. Weeks run Monday to Sunday (UTC). "Small" models have up to 4 billion parameters, or up to 10 billion when a version fits a computer with 16 GB of memory.`;
    $("built").textContent = `Data built ${D.built.slice(0, 10)}.`;
    if (window.ATLAS_CONFIG?.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(window.ATLAS_CONFIG.repoUrl)}">Source code</a>.`);
    document.querySelectorAll("details.week").forEach((d) => {
      d.addEventListener("toggle", () => d.open && fill(d));
      if (d.open) fill(d);
    });
    if (target) document.getElementById(target)?.scrollIntoView();
  }
  init();
})();
