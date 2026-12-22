// Side-by-side comparison of two to four models (compare.html).
// State lives in the #hash so a link reopens the same view: #m=<id>,<id>&hw=<device>&task=<task>&file=q4.
// Data: modeldata.js. What may be ranked against what: compare_rules.js.
(function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const M = window.ATLAS_MODELS, RULES = window.ATLAS_RULES, LIC = window.ATLAS_LIC, FAM = window.ATLAS_FAMILY, TRAY = window.ATLAS_TRAY, LAB = window.ATLAS_LABELS;
  const MAX = TRAY.MAX;
  const EV_HELP = {
    MEASURED: "Run by this project with its own test setup",
    PUBLISHED: "From a paper, model card, leaderboard or the model host",
    PREDICTED: "Computed by this project from other numbers",
  };
  const ev = (l) => (l ? `<span class="ev ${l.toLowerCase()}" title="${esc(EV_HELP[l])}">${l}</span>` : "");
  const SPEED = {
    gen_tok_s: ["tokens per second", ""], pp_tok_s: ["prompt tokens per second", ""],
    rtfx: ["× real time", ""], rtf: ["seconds per second of audio", "lower is faster"],
    s_per_image: ["seconds per image", "lower is faster"], s_per_video: ["seconds per video", "lower is faster"],
    images_s: ["images per second", ""], texts_s: ["texts per second", ""], pairs_s: ["question-and-text pairs per second", ""],
  };
  // Benchmark names and what each one tests, in plain words.
  const TESTS = {
    lmarena_text: ["LMArena, chat", "People compare two anonymous answers and vote"],
    ifeval: ["IFEval", "Follows exact instructions, such as a word limit"],
    gpqa_diamond: ["GPQA Diamond", "Graduate-level science questions"], aime: ["AIME", "Competition mathematics"],
    swebench_verified: ["SWE-bench Verified", "Fixes real bugs in software projects"], bigcodebench_complete: ["BigCodeBench", "Writes working Python functions"],
    livecodebench: ["LiveCodeBench", "Solves recent programming puzzles"],
    ruler_128k: ["RULER, 128k", "Finds facts in a book-length text"], longbench_v2: ["LongBench v2", "Answers questions about long documents"],
    open_asr_wer: ["Open ASR, word errors", "Share of words transcribed wrongly"], librispeech_clean_wer: ["LibriSpeech, word errors", "Share of words transcribed wrongly in clear read speech"],
    tts_intel_wer: ["Spoken words misheard", "Share of words a speech recognizer gets wrong in the generated voice"], tts_utmos: ["UTMOS, naturalness", "Predicted listener rating of the voice, 1 to 5"],
    speaker_sim: ["Voice match", "How close the copied voice is to the original, up to 1"], clone_wer: ["Copied voice, words misheard", "Share of words a speech recognizer gets wrong"],
    voicebench: ["VoiceBench", "Answers spoken questions"], mmau: ["MMAU", "Understands sounds, music and speech"],
    mmmu_val: ["MMMU", "College-level questions about images"], mathvista: ["MathVista", "Maths from charts and figures"],
    ocrbench: ["OCRBench", "Reads text in images, out of 1,000"], docvqa_anls: ["DocVQA", "Answers questions about scanned documents"],
    imagenet_top1: ["ImageNet", "Names the main object in a photo"], ade20k_miou: ["ADE20K", "Outlines every object in a scene"], coco_box_miou: ["COCO masks", "Outlines the object inside a box"],
    t2i_arena: ["Text-to-image arena", "People vote between two generated images"], clipscore_parti: ["CLIPScore", "How well the image matches the prompt"],
    edit_arena: ["Image-edit arena", "People vote between two edited images"], magicbrush_dino: ["MagicBrush", "How close the edit is to the target image"],
    vbench_total: ["VBench", "Quality of generated video"], vbench_i2v: ["VBench, image to video", "Quality of video made from a picture"], videomme: ["Video-MME", "Answers questions about videos"],
    omnibench: ["OmniBench", "Questions that need both image and sound"], mteb_mean: ["MTEB", "Average over 41 search and matching tasks"],
    rerank_ndcg10: ["Reranking, nDCG@10", "Puts the right search results on top"], clap_musiccaps: ["CLAP score", "How well the music matches the description"], fad: ["Audio distance", "Distance from real recordings"],
  };
  const EXAMPLES = [
    ["Chat", ["Qwen/Qwen2.5-7B-Instruct", "microsoft/Phi-4-mini-instruct", "meta-llama/Llama-3.2-3B-Instruct"]],
    ["Questions about images", ["Qwen/Qwen2.5-VL-3B-Instruct", "OpenGVLab/InternVL3-2B", "HuggingFaceTB/SmolVLM2-2.2B-Instruct"]],
    ["Speech to text", ["openai/whisper-large-v3-turbo", "openai/whisper-base", "nvidia/parakeet-tdt-0.6b-v3"]],
    ["Search your documents", ["Qwen/Qwen3-Embedding-0.6B", "google/embeddinggemma-300m", "intfloat/multilingual-e5-small"]],
  ];
  const st = { ids: [], hw: "", task: "", file: "best", meta: null, models: [], more: false, pairs: {} };

  const short = (id) => id.split("/").pop();
  const num = (v) => (v == null ? "" : v === 0 ? "0" : v >= 1000 ? Math.round(v).toLocaleString("en-US") : v >= 100 ? String(Math.round(v)) : v >= 10 ? v.toFixed(1) : v >= 1 ? v.toFixed(2) : v.toPrecision(2));
  const gb = (v) => (v >= 10 ? Math.round(v).toLocaleString("en-US") : v.toFixed(1)) + " GB";
  const params = (n) => (!n ? "unknown" : n >= 1e9 ? (n / 1e9).toFixed(n >= 1e10 ? 0 : 1) + " billion" : Math.round(n / 1e6) + " million");
  const day = (d) => { const t = new Date(d + "T00:00:00Z"); return isNaN(t) ? esc(d) : t.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }); };
  const none = (t) => `<span class="muted">${t}</span>`;
  const taskName = (id) => st.meta.areas.flatMap((a) => a.sub_areas).find((s) => s.id === id)?.name || id;
  const tier = () => st.meta.tiers.find((t) => t.id === st.hw);
  const url = () => TRAY.url(st.ids, { hw: st.hw, task: st.task, file: st.file });

  // ---------- state <-> link ----------
  function readHash() {
    const p = new URLSearchParams(location.hash.slice(1));
    const want = (p.get("m") || "").split(",").map((s) => s.trim()).filter(Boolean);
    st.ids = [...new Set(want)].slice(0, MAX);
    const ok = (id) => st.meta.tiers.some((t) => t.id === id);
    const saved = window.ATLAS_DEVICE?.saved();
    st.hw = [p.get("hw"), saved, st.meta.edge?.fit_tiers?.[0], st.meta.tiers[0].id].find(ok);
    st.task = p.get("task") || "";
    st.file = p.get("file") === "q4" ? "q4" : "best";
    return want.length > MAX ? `Only the first ${MAX} models in this link are shown.` : "";
  }
  function writeHash() { history.replaceState(null, "", st.ids.length ? url().slice(url().indexOf("#")) : location.pathname + location.search); }

  // ---------- which file of a model to look at ----------
  const variantName = (r) => r.quant_type || r.id.split("::").pop();
  const fileUrl = (r) => { const repo = r.variant_repo_id || r.model_id; return `https://huggingface.co/${repo}${r.variant_file ? "/blob/main/" + r.variant_file : ""}`; };
  const isQ4 = (r) => String(r.quant_type).toUpperCase() === "Q4_K_M";
  // -> { rec, fit: "fits" | "tight" | "no" | "unknown", speed }
  function pick(m) {
    const usable = tier()?.usable_mem_gb;
    const smallest = () => m.records.filter((r) => r.min_mem_gb != null && (r.bits_per_weight || 16) >= 3.5).sort((a, b) => a.min_mem_gb - b.min_mem_gb)[0];
    if (st.file === "q4") {
      const r = m.records.find(isQ4);
      return r ? { rec: r, fit: r.compute_fit?.[st.hw] || "unknown", speed: r.speed?.[st.hw] || null } : { rec: null, fit: "unknown", speed: null, no: "no such file in the atlas" };
    }
    const at = m.cells.filter((c) => c.compute_tier === st.hw && c.best_variant_id && c.feasibility !== "no");
    const c = at.find((x) => x.sub_area === st.task) || at[0];
    const r = c && m.records.find((x) => x.id === c.best_variant_id);
    if (r) return { rec: r, fit: c.feasibility, speed: c.speed || null };
    const s = smallest();
    return { rec: s || null, fit: s && usable != null && s.min_mem_gb > usable ? "no" : "unknown", speed: null };
  }
  // The original model's own test results: full precision first, then the closest file that was tested.
  function scoresOf(m) {
    const order = (r) => (r.quant_method === "none" ? 0 : r.quant_method === "fp8" ? 1 : 2);
    const out = {};
    for (const r of [...m.records].sort((a, b) => order(a) - order(b))) for (const [k, s] of Object.entries(r.raw_scores || {})) out[k] ||= { ...s, rec: r };
    return out;
  }
  const tasksOf = (m) => [...new Set(m.records.flatMap((r) => [r.sub_area, ...(r.secondary_sub_areas || [])]))];

  // ---------- table ----------
  const TAG = { best: (w) => `<span class="cmp-tag best">${w}</span>`, level: (w) => `<span class="cmp-tag">${w === "fastest" ? "about level" : "no clear lead"}</span>`, "": () => "" };
  const row = (head, hint, cells, cls = "") => `<tr${cls ? ` class="${cls}"` : ""}><th scope="row">${head}${hint ? `<span class="cmp-hint">${hint}</span>` : ""}</th>${cells.map((c) => `<td>${c}</td>`).join("")}</tr>`;
  const group = (title, hint) => `<tr class="cmp-group"><th colspan="${st.models.length + 1}" scope="colgroup"><span>${title}</span>${hint ? `<span class="cmp-hint">${hint}</span>` : ""}</th></tr>`;
  function sourceLink(s) {
    const src = (s.rec.sources || []).find((x) => x.id === s.source);
    let u = src?.url || "";
    if (u.startsWith("repo:")) u = window.ATLAS_CONFIG?.repoUrl ? `${window.ATLAS_CONFIG.repoUrl}/${u.slice(5)}` : "";
    return u ? `<a class="small" href="${esc(u)}" target="_blank" rel="noopener" title="${esc(src.title || "")}">source</a>` : "";
  }

  // Our own tests, compared item by item (tools/pair_tests.py). Full-precision results only.
  function pairOf(key, ss) {
    const t = st.pairs[key]; if (!t) return undefined;
    const at = ss.map((s) => (s && s.evidence_level === "MEASURED" && s.rec.quant_method === "none" ? t.models.indexOf(s.rec.model_id) : -1));
    return (i, j) => {
      const a = at[i], b = at[j];
      if (a < 0 || b < 0 || a === b) return null;
      const d = a > b ? t.lead[a][b] : t.lead[b][a];
      return a > b ? d : [-d[1], -d[0]];
    };
  }
  function scoreRow(key, all) {
    const ss = all.map((x) => x[key] || null), j = RULES.judgeScores(ss, pairOf(key, ss)), one = ss.find(Boolean);
    const [name, what] = TESTS[key] || [key, ""];
    const low = one.higher_is_better === false;
    const cells = ss.map((s, i) => {
      if (!s) return none("not tested");
      const n = RULES.normal(s), r = RULES.range(s);
      const val = n.unit === "%" ? `${n.value.toFixed(1)}%` : num(n.value);
      return `<strong>${val}</strong> ${TAG[j.marks[i]](low ? "lowest" : "highest")}
        ${r ? `<span class="cmp-sub">95% range ${n.unit === "%" ? `${Math.max(0, r[0]).toFixed(0)} to ${Math.min(100, r[1]).toFixed(0)}%` : `${num(r[0])} to ${num(r[1])}`}</span>` : ""}
        <span class="cmp-sub">${ev(s.evidence_level)} ${RULES.selfReported(s) ? "by its makers " : ""}${s.rec.quant_method === "none" ? "" : `on the ${esc(variantName(s.rec))} file `}${sourceLink(s)}</span>`;
    });
    return { j, name, html: row(esc(name), `${esc(what)}. ${low ? "Lower is better." : "Higher is better."}${j.note ? ` <em>${esc(j.note)}</em>` : ""}`, cells) };
  }

  const USE = { allowed: "Yes", conditional: "Yes, with conditions", prohibited: "No", unclear: "Unclear" };
  function draw() {
    const ms = st.models;
    $("cmp-result").hidden = !ms.length;
    $("cmp-examples").hidden = ms.length > 0;
    document.title = (ms.length ? ms.map((m) => short(m.id)).join(" vs ") + " · " : "Compare models · ") + "Open-Weight Model Atlas";
    if (!ms.length) return;
    // Tasks every model does come first; the rest stay selectable.
    const counts = new Map();
    ms.forEach((m) => tasksOf(m).forEach((t) => counts.set(t, (counts.get(t) || 0) + 1)));
    const order = st.meta.areas.flatMap((a) => a.sub_areas.map((s) => s.id));
    const tasks = [...counts.keys()].sort((a, b) => counts.get(b) - counts.get(a) || order.indexOf(a) - order.indexOf(b));
    const all = ms.map(scoresOf);
    const testsFor = (t) => (st.meta.areas.flatMap((a) => a.sub_areas).find((s) => s.id === t)?.metrics || []).map((x) => x.id);
    const shared = (k) => all.filter((x) => x[k]).length;
    if (!counts.has(st.task)) {
      // Default: a task they all do, with the most shared test results.
      const strength = (t) => counts.get(t) * 100 + testsFor(t).reduce((n, k) => n + (shared(k) > 1 ? shared(k) : 0), 0);
      st.task = [...tasks].sort((a, b) => strength(b) - strength(a))[0];
    }
    const common = tasks.filter((t) => counts.get(t) === ms.length);
    const opt = (t) => `<option value="${esc(t)}"${t === st.task ? " selected" : ""}>${esc(taskName(t))}</option>`;
    const rest = tasks.filter((t) => !common.includes(t));
    $("cmp-task").innerHTML = common.length && rest.length && ms.length > 1
      ? `<optgroup label="All of these models">${common.map(opt).join("")}</optgroup><optgroup label="Only some of them">${rest.map(opt).join("")}</optgroup>` : tasks.map(opt).join("");
    $("cmp-hw").innerHTML = st.meta.tiers.map((t) => `<option value="${esc(t.id)}"${t.id === st.hw ? " selected" : ""}>${esc(t.name)}</option>`).join("");
    const anyQ4 = ms.some((m) => m.records.some(isQ4));
    if (!anyQ4) st.file = "best";
    $("cmp-file-wrap").hidden = !anyQ4;
    $("cmp-file").value = st.file;
    writeHash();

    const p = ms.map(pick), base = ms.map((m) => m.records.find((r) => r.quant_method === "none") || m.records[0]);
    const head = `<thead><tr><td class="cmp-corner"></td>${ms.map((m, i) => `<th scope="col"><a href="model.html?id=${esc(encodeURIComponent(m.id).replace(/%2F/g, "/"))}">${esc(short(m.id))}</a>
      <span class="cmp-sub">by ${esc(m.id.split("/")[0])}</span><button type="button" class="link small" data-remove="${i}" aria-label="Remove ${esc(short(m.id))}">Remove</button></th>`).join("")}</tr></thead>`;

    // --- on your device
    const t = tier(), usable = t?.usable_mem_gb;
    const FIT = { fits: "Fits", tight: "Fits, but only just", no: "Does not fit", unknown: "Not checked" };
    const runs = p.map((x) => x.fit === "fits" || x.fit === "tight");
    const mem = RULES.judgeLeast(p.map((x) => x.rec?.min_mem_gb ?? null));
    const disk = RULES.judgeLeast(p.map((x) => x.rec?.disk_gb ?? null));
    const sp = RULES.judgeSpeed(p.map((x, i) => (runs[i] ? x.speed : null)));
    const metric = p.find((x, i) => runs[i] && x.speed)?.speed.metric;
    const device = [
      group("On your device", esc(t?.name || "") + (usable != null ? `, about ${gb(usable)} free for a model` : "")),
      row("Does it fit?", "", p.map((x, i) => (x.no ? none(esc(x.no)) : `<strong class="fit-${x.fit}">${FIT[x.fit]}</strong>${x.fit === "no" && st.file === "best" ? `<span class="cmp-sub">${base[i].role === "reference" ? "Listed as a bigger model for reference. " : ""}The smallest file the atlas lists is shown below.</span>` : ""}`))),
      row("File", "Q4 or 4-bit files are smaller; Q8 and 16-bit files keep more quality", p.map((x) => (x.rec ? `<a href="${esc(fileUrl(x.rec))}" target="_blank" rel="noopener">${esc(variantName(x.rec))}</a>` : none("none")))),
      row("Memory it needs", base.some((r) => r.context_length) ? "Text models: with a few pages of text loaded" : "", p.map((x, i) => (x.rec?.min_mem_gb != null ? `<strong>${gb(x.rec.min_mem_gb)}</strong> ${TAG[mem.marks[i]]("least")}<span class="cmp-sub">${ev(x.rec.evidence?.min_mem_gb)}</span>` : none("unknown")))),
      row("Download size", "", p.map((x, i) => (x.rec?.disk_gb != null ? `<strong>${gb(x.rec.disk_gb)}</strong> ${TAG[disk.marks[i]]("smallest")}` : none("unknown")))),
      row("Speed", `${metric ? esc(`${SPEED[metric]?.[0] || metric}${SPEED[metric]?.[1] ? "; " + SPEED[metric][1] : ""}`) : ""}${sp.note ? ` <em>${esc(sp.note)}</em>` : ""}`, p.map((x, i) => {
        if (!runs[i]) return none(x.fit === "no" ? "does not fit" : "not known");
        if (!x.speed) return none("not measured yet");
        return `<strong>${x.speed.low != null ? x.speed.value : num(x.speed.value)}</strong>${x.speed.std != null ? ` ± ${num(x.speed.std)}` : x.speed.low != null ? ` (${x.speed.low} to ${x.speed.high})` : ""} ${x.speed.metric !== metric ? esc(SPEED[x.speed.metric]?.[0] || x.speed.metric) : ""} ${TAG[sp.marks[i]]("fastest")}<span class="cmp-sub">${esc(LAB.speed(x.speed.metric, x.speed.value))}</span><span class="cmp-sub">${ev(x.speed.evidence_level)}</span>`;
      })),
    ];
    if (p.some((x) => x.rec?.quality_retained_pct?.value != null)) {
      device.push(row("Quality this file keeps", "Compared with the model's own full-size version. From a small test, so a rough guide", p.map((x) => {
        const q = x.rec?.quality_retained_pct;
        return q?.value != null ? `<strong>${Math.round(q.value)}%</strong><span class="cmp-sub">${ev(q.evidence_level)}</span>` : x.rec?.quant_method === "none" ? "Full-size file" : none("not known");
      })));
    }

    // --- quality: tests at least two of the models took, the chosen task's own tests first
    const own = testsFor(st.task);
    const keys = [...new Set([...own, ...all.flatMap((x) => Object.keys(x))])].filter((k) => shared(k) > 0);
    const both = keys.filter((k) => shared(k) > 1), single = keys.filter((k) => shared(k) === 1);
    const front = ms.length > 1 ? both : keys, extra = ms.length > 1 ? single : [];
    const rows = front.map((k) => ({ k, ...scoreRow(k, all) }));
    const quality = [group("Quality on the same tests", "Results are for the original full-size model. The smaller file you download can score lower.")];
    if (!rows.length) quality.push(`<tr><td colspan="${ms.length + 1}" class="muted">${ms.length > 1 ? "No test has been taken by two or more of these models, so their quality cannot be compared yet." : "No test results for this model yet."}</td></tr>`);
    quality.push(...rows.map((r) => r.html));
    if (extra.length) {
      quality.push(`<tr class="cmp-more"><td colspan="${ms.length + 1}"><button type="button" class="link" id="cmp-more" aria-expanded="${st.more}">${st.more ? "Hide" : "Show"} ${extra.length} test${extra.length === 1 ? "" : "s"} only one of these models has taken</button></td></tr>`);
      if (st.more) quality.push(...extra.map((k) => scoreRow(k, all).html));
    }

    // --- license and basics
    const use = (k) => base.map((r) => { const v = r.license_use_cases?.[k]; return v ? `<span class="use-${esc(v)}">${USE[v] || esc(v)}</span>` : none("not reviewed"); });
    const license = [
      group("License", "Guidance, not legal advice"),
      row("Type", "", base.map((r) => `${LIC.badge(r.license_tier, r.license_treatment_note)}<span class="cmp-sub">${esc((r.license_id || "no license given").replace(/^LicenseRef-/, ""))}</span>`)),
      row("Use inside a product or web service?", "", use("saas")),
      row("Publish your own version?", "", use("finetune_redistribute")),
    ];
    if (base.some((r) => r.gated_access)) license.push(row("Download", "", base.map((r) => (r.gated_access ? "Accept terms on Hugging Face first" : "Open to everyone"))));
    const newest = base.map((r) => r.release_date || "").reduce((a, b) => (b > a ? b : a), "");
    const basics = [
      group("About the model"),
      row("Released", "", base.map((r) => (r.release_date ? `${day(r.release_date)}${ms.length > 1 && r.release_date === newest && base.filter((x) => x.release_date === newest).length === 1 ? ` ${TAG.best("newest")}` : ""}` : none("unknown")))),
      row("Size", "Number of parameters", base.map((r) => `${params(r.params_total)}${r.params_active && r.params_active < r.params_total ? `<span class="cmp-sub">${params(r.params_active)} used at a time</span>` : ""}`)),
      row("Main task", "", base.map((r) => esc(taskName(r.sub_area)))),
    ];
    if (base.some((r) => r.context_length)) basics.push(row("Longest text it accepts", "In tokens; more text needs more memory", base.map((r) => (r.context_length ? r.context_length.toLocaleString("en-US") : none("unknown")))));
    basics.push(row("Family", "", base.map((r) => esc(FAM.familyOf(r)))));

    const active = document.activeElement?.id === "cmp-more";
    $("cmp-table").innerHTML = `<caption class="sr-only">${esc(ms.map((m) => short(m.id)).join(", "))} compared</caption>${head}${[device, quality, license, basics].map((g) => `<tbody>${g.join("")}</tbody>`).join("")}`;
    $("cmp-table").style.setProperty("--n", ms.length);
    if (active) $("cmp-more")?.focus();
    $("cmp-key").innerHTML = `${ev("MEASURED")} run by this project. ${ev("PUBLISHED")} taken from a leaderboard, paper or model card. ${ev("PREDICTED")} computed, not run. A model is marked as ahead only on the same test, with the same settings and the same kind of evidence. <a href="guide.html#scores">How to read a score</a>.`;
    drawSummary(ms, p, { runs, mem, sp }, rows.filter((r) => own.includes(r.k)), base, common.length);
  }

  // Two to four plain sentences, each from a row that could be ranked.
  function drawSummary(ms, p, d, rows, base, nCommon) {
    const box = $("cmp-summary");
    if (ms.length < 2) { box.innerHTML = '<p class="cmp-one">Add at least one more model to compare.</p>'; return; }
    const nm = (i) => `<strong>${esc(short(ms[i].id))}</strong>`, at = (marks) => marks.indexOf("best");
    const join = (a) => (a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]);
    const out = [];
    if (!nCommon) out.push("These models do different jobs, so read this as a list of facts, not a contest.");
    const no = p.map((x, i) => (x.fit === "no" ? i : -1)).filter((i) => i >= 0);
    if (no.length) out.push(`${no.length === ms.length ? "None of these models fits" : join(no.map(nm)) + (no.length > 1 ? " do not fit" : " does not fit")} on this device.`);
    const best = rows.filter((r) => at(r.j.marks) >= 0);
    for (const r of best) out.push(`${nm(at(r.j.marks))} scores best on ${esc(r.name)}${r.j.unsure ? ", though the margin of error is not known" : ""}.`);
    const close = rows.filter((r) => r.j.marks.includes("level"));
    if (close.length) out.push(`On ${join(close.map((r) => esc(r.name)))}, there is no clear lead${ms.length > 2 ? " among the top models" : ""}.`);
    if (!rows.length && nCommon) out.push(`There is no shared test for ${esc(taskName(st.task).toLowerCase())}, so quality cannot be compared yet.`);
    const f = at(d.sp.marks);
    if (f >= 0) out.push(`${nm(f)} is the fastest here, ${d.sp.ratio.toFixed(1)} times the speed of the next${p[f].speed.evidence_level === "PREDICTED" ? " (predicted)" : ""}.`);
    const l = at(d.mem.marks);
    if (l >= 0) out.push(`${nm(l)} needs the least memory, ${gb(p[l].rec.min_mem_gb)}.`);
    const nc = base.map((r, i) => (r.license_use_cases?.saas === "prohibited" ? i : -1)).filter((i) => i >= 0);
    if (nc.length) out.push(`${join(nc.map(nm))} may not be used in a commercial product.`);
    box.innerHTML = out.length ? `<h2>In short</h2><ul>${out.map((x) => `<li>${x}</li>`).join("")}</ul>` : "";
  }

  // ---------- loading ----------
  let seq = 0;
  const say = (t) => { $("cmp-msg").textContent = t; };
  async function refresh(note = "") {
    const my = ++seq;
    if (st.ids.length) say("Loading…");
    let got;
    try { got = await Promise.all(st.ids.map((id) => M.load(id))); }
    catch (e) { if (my === seq) say("Could not load the model data. Check your connection and try again."); return; }
    if (my !== seq) return;
    const lost = st.ids.filter((_, i) => !got[i]?.records?.length);
    st.models = got.filter((m) => m?.records?.length);
    st.ids = st.models.map((m) => m.id);
    TRAY.set(st.ids);
    const parts = [note, lost.length ? `Not in the atlas: ${lost.join(", ")}. It may have been renamed or removed.` : "", st.ids.length >= MAX ? `That is the most you can compare at once (${MAX}). Remove one to add another.` : ""].filter(Boolean);
    say(parts.join(" "));
    $("cmp-q").disabled = st.ids.length >= MAX;
    if (!st.ids.length) writeHash();
    draw();
  }
  function add(id) { if (!st.ids.includes(id) && st.ids.length < MAX) { st.ids.push(id); refresh(); } else if (st.ids.includes(id)) say(`${short(id)} is already in the comparison.`); }

  // ---------- model search box (ARIA combobox) ----------
  let hits = [], cur = -1, qseq = 0;
  function closeList() { $("cmp-list").hidden = true; $("cmp-q").setAttribute("aria-expanded", "false"); $("cmp-q").removeAttribute("aria-activedescendant"); cur = -1; }
  async function search() {
    const my = ++qseq, words = $("cmp-q").value.toLowerCase().split(/[\s,]+/).filter(Boolean);
    if (!words.length) { closeList(); return; }
    let rows;
    try { rows = await M.list(); } catch { say("Could not load the list of models. Try again."); return; }
    if (my !== qseq) return;
    // Models that do the same job and have test results come first: they compare best.
    const mine = new Set(st.models.map((m) => m.records[0].sub_area)), q = words.join(" ");
    const flat = (s) => s.toLowerCase().replace(/[-_]/g, " ");
    hits = rows.filter((r) => !st.ids.includes(r[0]) && words.every((w) => r[0].toLowerCase().includes(w)))
      .map((r) => { const n = flat(short(r[0])); return { r, s: (n === flat(q) ? 8 : n.startsWith(flat(q)) ? 4 : 0) + (mine.has(r[4]) ? 2 : 0) + (r[5] ? 3 : 0) - n.length / 200 }; })
      .sort((a, b) => b.s - a.s).slice(0, 12).map((x) => x.r);
    cur = -1;
    $("cmp-list").innerHTML = hits.length ? hits.map((r, i) => `<li role="option" id="cmp-o${i}" data-i="${i}" aria-selected="false"><span>${esc(short(r[0]))}</span>
      <span class="small muted">${esc(r[0].split("/")[0])} · ${esc(params(r[2]))} parameters · ${esc(taskName(r[4]))}${r[5] ? "" : " · no test results yet"}</span></li>`).join("")
      : '<li class="muted" role="option" aria-disabled="true" aria-selected="false">No model in the atlas has that name.</li>';
    $("cmp-list").hidden = false; $("cmp-q").setAttribute("aria-expanded", "true"); $("cmp-q").removeAttribute("aria-activedescendant");
  }
  function mark(i) {
    cur = (i + hits.length) % hits.length;
    [...$("cmp-list").children].forEach((li, k) => { li.setAttribute("aria-selected", String(k === cur)); if (k === cur) li.scrollIntoView({ block: "nearest" }); });
    $("cmp-q").setAttribute("aria-activedescendant", "cmp-o" + cur);
  }
  function choose(i) { const r = hits[i]; if (!r) return; $("cmp-q").value = ""; hits = []; closeList(); add(r[0]); }

  async function init() {
    st.meta = LAB.apply(await M.meta());
    st.pairs = await fetch("data/pair_tests.json").then((r) => (r.ok ? r.json() : {})).catch(() => ({})); // built with the site; optional
    if (window.ATLAS_CONFIG?.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(window.ATLAS_CONFIG.repoUrl)}">Source code</a>.`);
    $("cmp-q").oninput = search;
    $("cmp-q").onfocus = () => { if ($("cmp-q").value) search(); };
    $("cmp-q").onkeydown = (e) => {
      const open = !$("cmp-list").hidden;
      if (e.key === "Escape") closeList();
      else if (open && hits.length && (e.key === "ArrowDown" || e.key === "ArrowUp")) { e.preventDefault(); mark(e.key === "ArrowDown" ? cur + 1 : cur < 0 ? -1 : cur - 1); }
      else if (e.key === "Enter" && open) { e.preventDefault(); choose(Math.max(0, cur)); }
    };
    $("cmp-q").onblur = () => setTimeout(closeList, 150);
    $("cmp-list").onmousedown = (e) => e.preventDefault(); // keep focus in the box while clicking a result
    $("cmp-list").onclick = (e) => { const li = e.target.closest("[data-i]"); if (li) choose(+li.dataset.i); };
    $("cmp-hw").onchange = (e) => { st.hw = e.target.value; window.ATLAS_DEVICE?.save(st.hw); draw(); };
    $("cmp-task").onchange = (e) => { st.task = e.target.value; draw(); };
    $("cmp-file").onchange = (e) => { st.file = e.target.value; draw(); };
    $("cmp-table").onclick = (e) => {
      const b = e.target.closest("[data-remove]");
      if (b) { st.ids.splice(+b.dataset.remove, 1); refresh().then(() => $("cmp-q").focus()); }
      else if (e.target.id === "cmp-more") { st.more = !st.more; draw(); }
    };
    $("cmp-copy").onclick = async () => {
      const b = $("cmp-copy"); let ok = true;
      try { await navigator.clipboard.writeText(location.href); } catch { ok = false; }
      b.textContent = ok ? "Link copied" : "Copy it from the address bar";
      setTimeout(() => (b.textContent = "Copy link"), 2500);
    };
    window.addEventListener("hashchange", () => refresh(readHash()));
    const box = $("cmp-examples");
    box.innerHTML = `<h2>Or start with one of these</h2><div class="cmp-ex">${EXAMPLES.map(([t, ids]) => `<a href="${esc(TRAY.url(ids))}"><strong>${esc(t)}</strong><span>${esc(ids.map(short).join(", "))}</span></a>`).join("")}</div>`;
    let note = readHash();
    if (!st.ids.length) st.ids = TRAY.get();
    await refresh(note);
    M.index().then((x) => { $("snapshot").textContent = `Snapshot ${x.atlas_version}, built ${String(x.generated_at).slice(0, 10)}.`; $("sample-banner").hidden = !x.sample; }).catch(() => {});
  }
  init().catch((e) => say(`Could not load the atlas data: ${e.message}`));
})();
