// The short list of models to compare, kept for this browser tab (sessionStorage).
// Any page can show a Compare button with ATLAS_TRAY.button(id); once a model is picked,
// a bar at the bottom of the page links to compare.html. compare.html itself shows no bar.
(function () {
  "use strict";
  const KEY = "atlas-compare", MAX = 4;
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let ids = [];
  try { const v = JSON.parse(sessionStorage.getItem(KEY) || "[]"); if (Array.isArray(v)) ids = v.filter((x) => typeof x === "string").slice(0, MAX); } catch { /* storage blocked or damaged */ }
  // compare.html#m=<id>,<id>&hw=<device>&task=<task>; slashes stay readable.
  const enc = (s) => encodeURIComponent(s).replace(/%2F/g, "/");
  function url(list, { hw, task, file } = {}) {
    return "compare.html#m=" + list.map(enc).join(",") + (hw ? "&hw=" + enc(hw) : "") + (task ? "&task=" + enc(task) : "") + (file && file !== "best" ? "&file=" + enc(file) : "");
  }
  const label = (on) => (on ? "✓ In comparison" : "+ Compare");
  const button = (id) => {
    const on = ids.includes(id);
    return `<button type="button" class="link cmp-add" data-compare="${esc(id)}" aria-pressed="${on}" aria-label="Compare ${esc(id.split("/").pop())}">${label(on)}</button>`;
  };
  let bar = null;
  function draw(note) {
    document.querySelectorAll("[data-compare]").forEach((b) => {
      const on = ids.includes(b.dataset.compare);
      b.setAttribute("aria-pressed", String(on)); b.textContent = label(on);
    });
    if (document.getElementById("cmp-table")) return;
    if (!ids.length) { if (bar) bar.hidden = true; document.body.classList.remove("has-tray"); return; }
    if (!bar) {
      bar = document.createElement("div"); bar.className = "cmp-tray"; bar.setAttribute("role", "region"); bar.setAttribute("aria-label", "Models to compare");
      document.body.append(bar);
      bar.addEventListener("click", (e) => {
        const x = e.target.closest("[data-drop]");
        if (x) { toggle(x.dataset.drop); (bar.hidden ? null : bar.querySelector("button, a"))?.focus(); }
        else if (e.target.closest("[data-clear]")) set([]);
      });
    }
    // Device and task follow the page's own state in its #hash.
    const h = new URLSearchParams(location.hash.slice(1)), hw = h.get("hw");
    const href = url(ids, { hw: hw && hw !== "all" ? hw : "", task: h.get("task") });
    bar.hidden = false; document.body.classList.add("has-tray");
    bar.innerHTML = `<span class="cmp-tray-names">${ids.map((id) => `<span class="cmp-chip">${esc(id.split("/").pop())} <button type="button" data-drop="${esc(id)}" aria-label="Remove ${esc(id)}">×</button></span>`).join("")}</span>
      <span class="cmp-tray-act"><span class="small" role="status">${note || (ids.length < 2 ? "Pick one more to compare" : "")}</span>
      ${ids.length > 1 ? `<a class="btn-primary" href="${esc(href)}">Compare ${ids.length} models</a>` : ""}
      <button type="button" class="link" data-clear>Clear</button></span>`;
  }
  function set(list, note) {
    ids = [...new Set(list)].slice(0, MAX);
    try { sessionStorage.setItem(KEY, JSON.stringify(ids)); } catch { /* storage blocked: lasts for this page only */ }
    draw(note);
  }
  function toggle(id) {
    if (ids.includes(id)) set(ids.filter((x) => x !== id));
    else if (ids.length >= MAX) draw(`Up to ${MAX} models; remove one first`);
    else set([...ids, id]);
  }
  document.addEventListener("click", (e) => { const b = e.target.closest("[data-compare]"); if (b) toggle(b.dataset.compare); });
  window.addEventListener("hashchange", () => draw());
  window.ATLAS_TRAY = { MAX, get: () => [...ids], set, url, button, refresh: () => draw() };
  draw();
})();
