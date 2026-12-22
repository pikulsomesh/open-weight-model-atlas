// Small models that the atlas's own test could not tell apart from the best one (data/close_calls.json,
// written by tools/close_calls.py). Adds a badge to their names and one note under the top picks.
window.ATLAS_CLOSE = (() => {
  // What the test is, what its difference means in plain words, and what it leaves out. The badge and the
  // note always name the test: a tie here says nothing about other languages or harder material.
  const TESTS = {
    librispeech_clean_wer: { badge: "small, close on our English test", items: "short clips of English read aloud (LibriSpeech)",
      not: "other languages, noisy recordings or long ones", gap: (d) => `made ${d.toFixed(1)} more wrong words per 100` },
    rerank_ndcg10: { badge: "small, close on our science test", items: "science and health searches (SciFact and NFCorpus)",
      not: "other subjects, other languages or searches that need reasoning", gap: (d) => `scored ${(100 * d).toFixed(1)} points lower on a ranking score that goes to 100` },
  };
  let data = {};
  const ready = fetch("data/close_calls.json").then((r) => (r.ok ? r.json() : {})).catch(() => ({})).then((d) => { data = d; });
  const known = (sub) => { const t = data[sub]; return t && TESTS[t.metric] && t.close.length ? t : null; };
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const short = (id) => id.split("/").pop();

  function badge(sub, id) {
    const t = known(sub), c = t && t.close.find((x) => x.id === id);
    if (!c) return "";
    const T = TESTS[t.metric];
    const title = `${c.times_smaller} times smaller than ${short(t.best)}, the best small model we tested. ${t.items} ${T.items} were not enough to tell the two apart. Not tested: ${T.not}.`;
    return ` <span class="badge close-call" title="${esc(title)}">${T.badge}</span>`;
  }

  // fits: ids of the scored models shown for the chosen device; link: id -> address of its page.
  function note(sub, fits, link) {
    const t = known(sub), list = t ? t.close.filter((c) => fits.includes(c.id)) : [];
    if (!list.length) return "";
    const [a, ...rest] = list, T = TESTS[t.metric];
    const name = (c) => `<a href="${esc(link(c.id))}">${esc(short(c.id))}</a>`;
    const more = rest.length ? ` The same goes for ${rest.map((c) => `${name(c)} (${c.times_smaller} times smaller)`).join(", ").replace(/, ([^,]*)$/, " and $1")}.` : "";
    return `<p class="small hint close-note"><strong>Short on memory?</strong> ${name(a)} is ${a.times_smaller} times smaller than ${esc(short(t.best))}, the best small model we tested,
      and ${t.items} ${T.items} were not enough to tell the two apart. It ${T.gap(a.worse_by)}.${more}
      That does not prove they are equally good, and the test did not cover ${T.not}, so <a href="guide.html#own-test">try it on your own examples</a>.</p>`;
  }
  return { ready, badge, note };
})();
