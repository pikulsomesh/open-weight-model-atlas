// Finding a model by name on the Find a model page: name matching, and a result list that covers
// every task at once (the filters and the top picks show one task at a time). Also holds the size
// and release-date choices of the filters. app.js calls it through window.ATLAS_SEARCH.
// The list of all models (data/atlas/search.json, tools/split_atlas.py) loads on the first search.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ---------- filter choices ----------
  // Bounds follow the size bands of config/taxonomy.yaml (1B and 4B parameters).
  const SIZES = [
    { id: "tiny", label: "Tiny: under 1 billion parameters", chip: "Tiny (under 1B)", test: (n) => n != null && n < 1e9 },
    { id: "small", label: "Small: 1 to 4 billion", chip: "Small (1 to 4B)", test: (n) => n >= 1e9 && n <= 4e9 },
    { id: "medium", label: "Larger: over 4 billion", chip: "Larger (over 4B)", test: (n) => n > 4e9 },
  ];
  // Counted back from the date of the data, not from today, so a link keeps its meaning.
  const SINCE = [
    { id: "3m", months: 3, label: "Last 3 months" },
    { id: "6m", months: 6, label: "Last 6 months" },
    { id: "12m", months: 12, label: "Last 12 months" },
  ];
  function sinceDate(id, asOf) {
    const s = SINCE.find((x) => x.id === id); if (!s) return "";
    const d = new Date(String(asOf).slice(0, 10) + "T00:00:00Z"), day = d.getUTCDate();
    d.setUTCDate(1); d.setUTCMonth(d.getUTCMonth() - s.months);
    d.setUTCDate(Math.min(day, new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate()));
    return d.toISOString().slice(0, 10);
  }
  const SORTS = [
    { id: "quality", label: "Best quality" }, { id: "speed", label: "Fastest" },
    { id: "size", label: "Smallest" }, { id: "new", label: "Newest" },
  ];

  // ---------- name matching ----------
  // Names people use for a publisher that differ from its Hugging Face account name.
  const PUBLISHER = {
    "meta-llama": "meta", facebook: "meta", "zai-org": "zhipu z.ai", thudm: "zhipu", "01-ai": "yi 01.ai", baai: "beijing academy",
    qwen: "alibaba", "alibaba-nlp": "alibaba", "wan-ai": "alibaba", funaudiollm: "alibaba", paddlepaddle: "baidu", huggingfacetb: "hugging face",
    allenai: "ai2 allen institute", tiiuae: "tii", "black-forest-labs": "bfl", coherelabs: "cohere", tencentarc: "tencent",
  };
  const RE_ESC = /[.*+?^${}()|[\]\\]/g;
  const squeeze = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, "");
  // "qwen 3 4b" -> ["qwen3", "4b"]: a bare number belongs to the word before it.
  function words(q) {
    const out = [];
    for (const w of q.toLowerCase().split(/[\s_\-\/,:]+/).filter(Boolean)) {
      if (/^\d+(\.\d+)?$/.test(w) && out.length && /\p{L}$/u.test(out[out.length - 1])) out[out.length - 1] += w;
      else out.push(w);
    }
    return out;
  }
  // One word as a pattern. Separators between letters and digits are optional (gpt2 = GPT-2) and a
  // number must match whole (4b is not 14b, llama 3 is not llama-34b).
  function wordRe(w) {
    const parts = w.match(/\d+(?:\.\d+)*|[^\d]+/g) || [w];
    const body = parts.map((p) => p.replace(RE_ESC, "\\$&")).join("[\\s\\-_./]*");
    const start = /^\d/.test(w) ? "(?<![\\d.])" : w.length < 3 ? "(?<!\\p{L})" : "";
    return new RegExp(start + body + (/\d$/.test(w) ? "(?!\\d)" : ""), "u");
  }
  // Returns f(id, family) -> 0 (no match) or a rank, higher = closer to what was typed.
  function matcher(q) {
    const ws = words(q || "");
    if (!ws.length) return () => 1;
    const res = ws.map(wordRe), sq = squeeze(q);
    const sqRe = sq.length >= 4 ? new RegExp((/^\d/.test(sq) ? "(?<!\\d)" : "") + sq + (/\d$/.test(sq) ? "(?!\\d)" : ""), "u") : null;
    return (id, family) => {
      const low = id.toLowerCase(), [org, name = org] = low.split("/");
      const hay = `${low} ${String(family || "").toLowerCase()} ${PUBLISHER[org] || ""}`;
      if (low === q || name === q) return 6;
      const sn = squeeze(name);
      if (sqRe && sn === sq) return 6;
      if (sqRe && sn.startsWith(sq) && sqRe.test(sn)) return 5;
      if (squeeze(org) === sq) return 4;
      if (sqRe && (sqRe.test(sn) || sqRe.test(squeeze(low)))) return 3;
      if (res.every((r) => r.test(name))) return 3;
      return res.every((r) => r.test(hay)) ? 2 : 0;
    };
  }

  // ---------- everyday words for tasks ----------
  const TASK_WORDS = {
    "text.chat": "chatbot assistant chatgpt writing", "text.reasoning": "math maths science logic", "text.coding": "programming code developer",
    "text.summarization": "summary summarise summarize", "text.long_context": "long documents book",
    "speech.asr": "transcribe transcription speech to text dictation subtitles captions stt", "speech.tts": "read aloud voice speak narration speech synthesis tts",
    "speech.s2s": "voice assistant spoken conversation", "speech.voice_cloning": "clone voice",
    "vision.vqa": "describe image photo question vlm caption", "vision.ocr_document": "scan pdf receipt read text from image document",
    "vision.classification_detection": "object detection recognise recognize count objects", "vision.segmentation": "cut out background mask",
    "imagegen.t2i": "draw picture art image generator generate images create image", "imagegen.editing": "photo editing retouch edit photo",
    "video.t2v": "make video generator generate video", "video.i2v": "animate photo", "video.understanding": "analyse analyze video",
    "retrieval.embeddings": "semantic search similarity rag vector embedding", "retrieval.reranking": "search ranking reranking",
    "audio.music_gen": "song music generator", "audio.understanding": "sound recognition",
  };
  function tasksFor(q, tasks) {
    const ql = q.toLowerCase().trim();
    if (ql.length < 3) return [];
    const re = new RegExp("(^|[^\\p{L}])" + ql.replace(RE_ESC, "\\$&"), "u");
    return tasks.filter((t) => re.test(`${t.name} ${t.tech || ""} ${TASK_WORDS[t.id] || ""}`.toLowerCase())).slice(0, 4);
  }

  // ---------- spelling help ----------
  function distance(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
      const cur = [i];
      for (let j = 1; j <= b.length; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = cur;
    }
    return prev[b.length];
  }
  // Closest family, publisher or name word to the first letters-only word typed ("mistrel" -> "mistral").
  function didYouMean(q, rows) {
    const w = (q.toLowerCase().match(/\p{L}{4,}/u) || [])[0]; if (!w) return "";
    const count = new Map();
    for (const r of rows) for (const t of new Set(`${r.id} ${r.fam}`.toLowerCase().match(/\p{L}{4,}/gu) || [])) count.set(t, (count.get(t) || 0) + 1);
    const max = w.length >= 7 ? 2 : 1;
    let best = "", bd = max + 1, bn = 0;
    for (const [t, n] of count) { if (n < 2) continue; const d = distance(w, t, max); if (d && (d < bd || (d === bd && n > bn))) { best = t; bd = d; bn = n; } }
    return bd <= max ? q.toLowerCase().replace(w, best) : "";
  }

  // ---------- every model, whatever its task ----------
  let index = null;
  const unpack = (j) => j.rows.map((row) => {
    const o = Object.fromEntries(j.columns.map((c, i) => [c, row[i]]));
    return { id: o.model_id, tasks: o.tasks.map((i) => j.tasks[i]), params: o.params_total, lic: o.license_tier, released: o.release_date,
      large: o.role === "reference", scored: !!o.scored, original: !o.base_model, fits: o.fits.map((i) => j.tiers[i]), fam: window.ATLAS_FAMILY.familyOf({ model_id: o.model_id, family: o.family, base_model: o.base_model }) };
  });
  // Unsplit data (local preview, sample): the same rows from the full records.
  function fromAtlas(atlas) {
    const by = new Map();
    for (const r of atlas.records) if (!by.has(r.model_id)) by.set(r.model_id, { id: r.model_id, tasks: [], home: r.sub_area, params: r.params_total, lic: r.license_tier, released: r.release_date, large: r.role === "reference", scored: false, original: !r.base_model, fits: [], fam: window.ATLAS_FAMILY.familyOf(r) });
    for (const r of atlas.records) if (Object.values(r.norm_score || {}).some((s) => s.value != null)) by.get(r.model_id).scored = true;
    for (const c of atlas.cells) { const m = by.get(c.model_id); if (!m) continue; if (!m.tasks.includes(c.sub_area)) m.tasks.push(c.sub_area); if (c.feasibility !== "no" && c.best_variant_id && !m.fits.includes(c.compute_tier)) m.fits.push(c.compute_tier); }
    for (const m of by.values()) if (!m.tasks.length) m.tasks.push(m.home);
    return [...by.values()];
  }
  function load(atlas) {
    if (!index) {
      index = atlas ? Promise.resolve(fromAtlas(atlas)) : fetch("data/atlas/search.json").then((r) => { if (!r.ok) throw new Error("search.json " + r.status); return r.json(); }).then(unpack);
      index.catch(() => { index = null; });
    }
    return index;
  }

  // Where a model name leads. The one place to change when models get their own page.
  const modelHref = (id) => "model.html?id=" + encodeURIComponent(id).replace(/%2F/g, "/");

  const PAGE = window.matchMedia?.("(max-width: 640px)").matches ? 4 : 8;
  let shown = PAGE, lastQ = "", seq = 0;
  // ctx: { q, sub, hw, tier (name), atlas (unsplit data or null), tasks [{id,name}], badge(tier), fmtParams, fmtDate }
  async function renderResults(box, ctx) {
    const my = ++seq;
    if (!ctx.q) { box.hidden = true; box.innerHTML = ""; lastQ = ""; return; }
    if (ctx.q !== lastQ) { shown = PAGE; lastQ = ctx.q; }
    let rows;
    try { rows = await load(ctx.atlas); }
    catch { if (my === seq) { box.hidden = false; box.innerHTML = '<p class="muted">The list of all models could not be loaded, so only the task chosen below is searched. Check your connection and try again.</p>'; } return; }
    if (my !== seq) return;
    const taskName = Object.fromEntries(ctx.tasks.map((t) => [t.id, t.name]));
    const m = matcher(ctx.q);
    const fitsHere = (r) => ctx.hw === "all" || r.fits.includes(ctx.hw);
    // Closest name first; then models that run on small devices, with a quality score, listed under the
    // open task, originals before fine-tunes, newest first.
    const hits = rows.map((r) => ({ r, k: m(r.id, r.fam) })).filter((x) => x.k)
      .sort((a, b) => b.k - a.k || a.r.large - b.r.large || b.r.scored - a.r.scored || b.r.tasks.includes(ctx.sub) - a.r.tasks.includes(ctx.sub) || b.r.original - a.r.original || String(b.r.released).localeCompare(String(a.r.released)) || a.r.id.localeCompare(b.r.id));
    const tasks = tasksFor(ctx.q, ctx.tasks);
    const taskLine = tasks.length ? `<p class="sr-tasks">Looking for a task? ${tasks.map((t) => `<button type="button" data-go-task="${esc(t.id)}">${esc(t.name)}</button>`).join(" ")}</p>` : "";
    box.hidden = false;
    if (!hits.length) {
      const dym = tasks.length ? "" : didYouMean(ctx.q, rows);
      box.innerHTML = `${taskLine}<p><strong>No model in the atlas is called “${esc(ctx.q)}”.</strong> ${dym && dym !== ctx.q ? `Did you mean <button type="button" class="link" data-find="${esc(dym)}">${esc(dym)}</button>?` : "Try a shorter name, such as “qwen” or “whisper”."}
        <button type="button" class="link" data-find="">Clear the search</button></p>`;
      return;
    }
    const status = (r) => r.large ? "No version that fits a 16 GB computer, kept for comparison"
      : ctx.hw === "all" ? (r.fits.length ? `Fits ${r.fits.length} device type${r.fits.length === 1 ? "" : "s"}` : "No file known to fit these devices")
        : fitsHere(r) ? `Fits: ${ctx.tier}` : r.fits.length ? `${ctx.mobile ? "No ready-to-run file that fits" : "Does not fit"}: ${ctx.tier}` : "No file known to fit these devices";
    const row = ({ r }) => {
      const go = r.tasks.includes(ctx.sub) ? ctx.sub : r.tasks[0];
      const names = r.tasks.map((t) => taskName[t] || t);
      return `<li><div class="sr-main"><a href="${esc(modelHref(r.id))}">${esc(r.id.split("/").pop())}</a> <span class="small muted">by ${esc(r.id.split("/")[0])}</span></div>
        <div class="small muted">${esc(names.slice(0, 2).join(", "))}${names.length > 2 ? ` and ${names.length - 2} more` : ""} · ${ctx.fmtParams(r.params)} · ${ctx.badge(r.lic)}${r.released ? ` · ${esc(ctx.fmtDate(r.released))}` : ""}</div>
        <div class="small sr-fit${!r.large && fitsHere(r) && r.fits.length ? " ok" : ""}">${esc(status(r))}</div>
        <button type="button" class="link small" data-show="${esc(r.id)}" data-task="${esc(go)}" aria-label="See scores for ${esc(r.id)}">See scores</button></li>`;
    };
    box.innerHTML = `${taskLine}<h2>${hits.length.toLocaleString("en-US")} model${hits.length === 1 ? "" : "s"} matching “${esc(ctx.q)}”</h2>
      <p class="small muted">From every task, whatever the other filters say. The picks further down use your filters too.</p>
      <ol class="sr-list">${hits.slice(0, shown).map(row).join("")}</ol>
      ${hits.length > shown ? `<button type="button" data-sr-more>Show more (${(hits.length - shown).toLocaleString("en-US")} left)</button>` : ""}`;
    box.querySelector("[data-sr-more]")?.addEventListener("click", () => {
      const from = shown; shown += 20;
      renderResults(box, ctx).then(() => box.querySelectorAll(".sr-list li a")[from]?.focus());
    });
  }

  window.ATLAS_SEARCH = { SIZES, SINCE, SORTS, sinceDate, matcher, tasksFor, didYouMean, modelHref, renderResults };
})();
