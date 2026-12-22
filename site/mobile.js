// Phones and small tablets (index.html): the filters and the model details open as a sheet over
// the page. app.js keeps owning both elements; this file only watches them (class "open" on
// #filters, the hidden attribute on #detail) and adds what a sheet needs: a title bar and a
// "Show results" button, focus, Escape, and the phone's Back button closing the sheet.
// Load it before app.js, so its hashchange listener runs first. Styles: mobile.css.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const small = window.matchMedia("(max-width: 860px)");
  const filters = $("filters"), detail = $("detail"), toggle = $("filters-toggle");
  if (!filters || !detail || !toggle) return;
  const root = document.documentElement;

  // <section>, not <div>: atlas.css styles .f-group:last-of-type.
  filters.insertAdjacentHTML("afterbegin", '<section class="sheet-head"><strong>Filters</strong><button type="button" data-sheet-close aria-label="Close filters">×</button></section>');
  filters.insertAdjacentHTML("beforeend", '<section class="sheet-foot"><button type="button" class="primary" data-sheet-close="results">Show results</button></section>');
  const showBtn = filters.querySelector('[data-sheet-close="results"]');

  let cur = null; // { el, opener, inert: [elements], url, toResults }
  const backdrop = document.createElement("div");
  backdrop.className = "sheet-backdrop";
  backdrop.onclick = () => shut();

  const isOpen = (el) => (el === filters ? el.classList.contains("open") : !el.hidden);
  // Close through the element's own switch; the observer below does the rest.
  function shut() {
    if (!cur) return;
    if (cur.el === filters) { filters.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); }
    else detail.hidden = true;
  }

  function open(el) {
    cur = { el, opener: document.activeElement, inert: [] };
    el.classList.add("sheet");
    el.setAttribute("role", "dialog"); el.setAttribute("aria-modal", "true");
    if (el === detail) el.setAttribute("aria-label", "Model details");
    // Everything outside the sheet is out of reach for the keyboard and screen readers.
    for (let n = el; n !== document.body; n = n.parentElement)
      for (const s of n.parentElement.children) if (s !== n && !s.inert && !/^(SCRIPT|STYLE)$/.test(s.tagName)) { s.inert = true; cur.inert.push(s); }
    document.body.appendChild(backdrop);
    root.classList.add("sheet-open");
    el.scrollTop = 0;
    history.pushState({ sheet: true }, "");
    focusSheet();
  }
  const focusSheet = () => cur.el.querySelector(cur.el === filters ? "[data-sheet-close]" : ".close")?.focus({ preventScroll: true });

  function close(fromBack) {
    const c = cur; cur = null;
    c.el.classList.remove("sheet");
    c.el.removeAttribute("role"); c.el.removeAttribute("aria-modal");
    if (c.el === detail) c.el.removeAttribute("aria-label");
    c.inert.forEach((s) => (s.inert = false));
    backdrop.remove();
    root.classList.remove("sheet-open");
    const after = () => {
      if (c.toResults) $("sub-info")?.scrollIntoView();
      else (c.opener?.isConnected && c.opener !== document.body ? c.opener : c.el === filters ? toggle : null)?.focus({ preventScroll: true });
    };
    if (fromBack || !history.state?.sheet) after();
    else { leaving = { url: location.href, after }; history.back(); }
  }

  // Leaving the sheet's history entry goes back to the address from before it opened. The filters
  // may have changed since, so put the current address back and hide that hash change from app.js.
  let leaving = null, skipHash = false, lastUrl = location.href;
  window.addEventListener("popstate", () => {
    const back = leaving; leaving = null;
    if (!back && !cur) return;
    const url = back ? back.url : lastUrl;
    if (new URL(url).hash !== location.hash) { skipHash = true; setTimeout(() => (skipHash = false), 200); }
    history.replaceState(null, "", url);
    if (back) back.after();
    else { const c = cur; close(true); if (c.el === filters) { filters.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); } else detail.hidden = true; }
  });
  window.addEventListener("hashchange", (e) => { if (skipHash) { skipHash = false; e.stopImmediatePropagation(); } }, true);

  function sync(el) {
    if (cur && cur.el === el && !isOpen(el)) close(false);
    else if (!cur && isOpen(el) && small.matches) open(el);
    // Details replaced while open (its close button was re-created).
    else if (cur && cur.el === el && !el.contains(document.activeElement)) focusSheet();
  }
  new MutationObserver(() => sync(filters)).observe(filters, { attributes: true, attributeFilter: ["class"] });
  new MutationObserver(() => sync(detail)).observe(detail, { attributes: true, attributeFilter: ["hidden"] });

  // "Show 41 models": the count comes from the table's corner cell, rebuilt on every change.
  function count() {
    lastUrl = location.href;
    const t = $("matrix").querySelector("th.corner")?.textContent.trim();
    showBtn.textContent = t ? `Show ${t}` : /Loading/.test($("matrix").textContent) ? "Loading…" : "No models match";
  }
  new MutationObserver(count).observe($("matrix"), { childList: true });

  filters.addEventListener("click", (e) => {
    const b = e.target.closest("[data-sheet-close]"); if (!b || !cur) return;
    cur.toResults = b.dataset.sheetClose === "results"; shut();
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && cur) { e.preventDefault(); shut(); } });
  // Rotating or widening past the breakpoint: back to the normal layout.
  small.addEventListener("change", () => { if (!small.matches && cur) { if (cur.el === filters) shut(); else close(false); } });
})();
