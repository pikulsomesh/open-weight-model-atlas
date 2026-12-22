// Light / dark mode with a sun-moon toggle in the page header. Loaded in <head> on every page
// so the saved choice applies before the first paint. With no saved choice the page follows
// the device setting. Colours live in styles.css under :root[data-theme="dark"].
(function () {
  "use strict";
  const KEY = "atlas-theme";
  const root = document.documentElement;
  const mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  let saved = null;
  try { saved = localStorage.getItem(KEY); } catch { /* storage blocked */ }
  const system = () => (mq && mq.matches ? "dark" : "light");
  const apply = (t) => { root.dataset.theme = t; };
  apply(saved === "light" || saved === "dark" ? saved : system());

  const SUN = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>';
  const MOON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11z"/></svg>';

  // "Skip to the content" link, first in the Tab order of every page.
  function skipLink() {
    const main = document.querySelector("main"); if (!main || document.querySelector(".skip-link")) return;
    main.id ||= "main"; main.tabIndex = -1;
    const a = document.createElement("a");
    a.href = "#" + main.id; a.className = "skip-link"; a.textContent = "Skip to the content";
    // Move focus directly: pages keep their own settings in the address after "#".
    a.onclick = (e) => { e.preventDefault(); main.focus(); main.scrollIntoView(); };
    document.body.prepend(a);
  }
  function mount() {
    skipLink();
    const head = document.querySelector("header.top");
    if (!head || document.getElementById("theme-toggle")) return;
    const b = document.createElement("button");
    b.type = "button"; b.id = "theme-toggle"; b.className = "theme-toggle";
    const update = () => {
      const dark = root.dataset.theme === "dark";
      // Show where a click takes you: the sun in dark mode, the moon in light mode.
      b.innerHTML = dark ? SUN : MOON;
      b.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
      b.title = b.getAttribute("aria-label");
    };
    b.onclick = () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      apply(next);
      try { localStorage.setItem(KEY, next); } catch { /* storage blocked */ }
      update();
    };
    if (mq) mq.addEventListener?.("change", () => { let s = null; try { s = localStorage.getItem(KEY); } catch { /* */ } if (!s) { apply(system()); update(); } });
    update();
    head.appendChild(b);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();

  // Folded sections: charts that size to their box redraw when opened, and a link to
  // an id inside a folded section opens it.
  document.addEventListener("toggle", (e) => { if (e.target.open) window.dispatchEvent(new Event("resize")); }, true);
  const openHash = () => {
    let id = location.hash.slice(1);
    try { id = decodeURIComponent(id); } catch { /* a malformed link: use it as it is */ }
    const el = id && document.getElementById(id);
    for (let d = el; d; d = d.parentElement) if (d.tagName === "DETAILS") d.open = true;
  };
  window.addEventListener("hashchange", openHash);
  document.addEventListener("DOMContentLoaded", openHash);
})();
