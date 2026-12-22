// Offline test for the atlas page (site/index.html) on the sample data.
// Run: node tests/browser/atlas_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
import { existsSync } from "node:fs";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 8865 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  // UI checks run on the fictitious sample so they do not depend on the snapshot.
  await page.route(/\/data\/atlas(\.json|\/index\.json)$/, (r) => r.fulfill({ status: 404, body: "" }));
  // Default view: a shortlist for the edge device tier (meta.edge.fit_tiers), one matrix column.
  await page.goto(`http://localhost:${port}/`);
  await page.waitForSelector("#shortlist h2, #shortlist p");
  const hwVal = () => page.$eval('#hw input:checked', (i) => i.value);
  const pickHw = async (v) => {
    if (await page.getAttribute("#hw [data-hw-more]", "aria-expanded") === "false") await page.click("#hw [data-hw-more]");
    await page.check(`#hw input[value="${v}"]`);
  };
  const defHw = await hwVal();
  const fitTier = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).edge?.fit_tiers?.[0]);
  if (fitTier && defHw !== fitTier) fail(`default hardware should be ${fitTier}, got ${defHw}`);
  if (fitTier && !(await page.$$("#shortlist .pick")).length && !/No model fits/.test(await page.textContent("#shortlist"))) fail("shortlist should show picks or say none fit");
  if ((await page.$$("#shortlist .pick")).length > 3) fail("show at most three top picks");
  // First visit: the guessed device is shown for confirmation; Yes keeps it and hides the question.
  if (!(await page.isVisible("#device-check"))) fail("first visit should ask to confirm the device");
  await page.click('#device-check button.primary');
  if (await page.isVisible("#device-check")) fail("confirming should hide the device question");
  // A bare visit does not recommend models whose license nobody has checked, and says how to run a pick.
  if (await page.$eval("#lic-use input:checked", (i) => i.value) !== "research") fail("a bare visit should start on personal use or research");
  if (!(await page.$$eval("#matrix th a[title]", (a) => a.every((x) => x.href.includes("&lic=ABCD"))))) fail("model links should carry the license choice");
  // Scored and unscored models are never ranked together.
  const quality = await page.$$eval("#shortlist .pick", (els) => els.map((e) => /%/.test(e.querySelector("dd").textContent)));
  if (new Set(quality).size > 1) fail("top picks mix scored and unscored models");
  if (await page.$("#shortlist [data-run]")) {
    await page.click("#shortlist [data-run]");
    if (!/How to run/.test(await page.textContent("#run-panel"))) fail("How to run it should open the steps");
    await page.click("#shortlist [data-run]");
    if (await page.isVisible("#run-panel")) fail("a second click should close the steps");
  }
  // Every task and device in the data has a plain name.
  const unnamed = await page.evaluate(async () => { const m = window.ATLAS_LABELS.apply(await (await fetch("data/meta.json")).json());
    return [...m.tiers, ...m.areas.flatMap((a) => a.sub_areas)].filter((x) => x.name === x.tech && x.id !== "text.small_edge").map((x) => x.id); });
  if (unnamed.length) fail("no plain name in labels.js for: " + unnamed.join(", "));
  await page.goto(`http://localhost:${port}/#hw=all`);
  await page.waitForSelector("#matrix thead th", { state: "attached" });
  if (await page.isHidden("#sample-banner")) fail("sample banner should show when atlas.json is missing");
  // Columns = compute tiers, rows = models.
  const nTiers = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).tiers.length);
  const cols = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (cols !== nTiers) fail(`expected ${nTiers} compute-tier columns, got ${cols}`);
  const nRows = () => page.$$eval("#matrix tbody tr", (r) => r.length);
  const rows = await nRows();
  if (rows < 2) fail("expected models as rows, got " + rows);
  await page.click("details.f-more summary");
  await page.check("#show-large");
  const rowsAll = await nRows();
  if (!(rowsAll > rows)) fail("show-large should add reference rows");
  // License tiers show plain-language names, not bare letters.
  const legend = await page.textContent("#lic-legend");
  for (const w of ["Commercial OK", "Non-commercial", "Not reviewed"]) if (!legend.includes(w)) fail("license legend missing " + w);
  await page.check('#lic-use input[value="permissive"]');
  if (!page.url().includes("lic=A")) fail("use preset should set the tiers in the URL");
  await page.check('#lic-use input[value="any"]');
  await page.click("details.lic-more summary");
  await page.uncheck('#lic-boxes input[value="D"]');
  if (await page.$eval("#lic-use input:checked", (i) => i.value) !== "custom") fail("custom tier pick should show as custom");
  const rows2 = await nRows();
  if (!(rows2 < rowsAll)) fail("license filter did not remove a row");
  if (!page.url().includes("lic=")) fail("filters should be kept in the URL");
  // Cell detail.
  await page.click("#matrix td[data-cell]");
  await page.waitForSelector("#detail:not([hidden])");
  const d = await page.textContent("#detail");
  if (!/not legal advice/i.test(d)) fail("detail must say not legal advice");
  if (!/Can I use it for/.test(d)) fail("detail should show the use-case table");
  // Evidence filter: the sample has no MEASURED numbers, so "Measured speed" empties the matrix.
  await page.selectOption("#ev-filter", "speed");
  if (!/No models match/.test(await page.textContent("#matrix"))) fail("evidence filter should drop unmeasured models");
  if (!page.url().includes("ev=speed")) fail("evidence filter should be kept in the URL");
  await page.selectOption("#ev-filter", "all");
  // Hardware: one device = one column, kept in the URL.
  // A non-default device goes into the URL; the default (edge tier) is left out of it.
  const hwOpts = await page.$$eval("#hw input", (o) => o.map((x) => x.value).filter((v) => v !== "all"));
  const hwId = hwOpts.includes("gpu_16g") ? "gpu_16g" : hwOpts[hwOpts.length - 1];
  await pickHw(hwId);
  const oneCol = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (oneCol !== 1 && !/No models match/.test(await page.textContent("#matrix"))) fail("one device should show one column, got " + oneCol);
  if (!page.url().includes("hw=" + hwId)) fail("hardware should be kept in the URL");
  await pickHw("all");
  if (!page.url().includes("hw=all")) fail("compare-all should be kept in the URL");
  // Family filter: options come from the data; picking one keeps only that family.
  const fams = await page.$$eval("#fam input", (o) => o.map((x) => x.value).filter(Boolean));
  if (!fams.length) fail("family dropdown is empty");
  await page.check(`#fam input[value="${fams[0]}"]`);
  const famRows = await page.$$eval("#matrix tbody th .muted", (t) => t.map((x) => x.textContent));
  if (!famRows.length || famRows.some((t) => !t.includes(fams[0]))) fail("family filter kept other families: " + famRows.join(" | "));
  if (!page.url().includes("fam=")) fail("family should be kept in the URL");
  await page.check('#fam input[value=""]');
  // Name search: covers every task, is kept in the link, and forgives spacing and typos.
  const typed = async (q) => { await page.fill("#search", q); await page.waitForFunction((x) => decodeURIComponent(location.hash.replace(/\+/g, " ")).includes("find=" + x) || (!x && !location.hash.includes("find=")), q); await page.waitForTimeout(100); };
  const results = () => page.$$eval("#search-results .sr-list li a", (a) => a.map((x) => x.getAttribute("href")));
  const sample = await page.evaluate(async () => (await (await fetch("data/sample_atlas.json")).json()).records.map((r) => [r.model_id, r.sub_area]));
  const here = await page.$eval('#areas input[name="task"]:checked', (i) => i.value);
  const [other, otherTask] = sample.find(([, t]) => t !== here);
  await typed(other.toLowerCase());
  if (!(await results()).some((h) => h.endsWith(other))) fail("search should find a model listed under another task: " + other);
  await page.click(`#search-results [data-show="${other}"]`);
  await page.waitForFunction((t) => location.hash.includes("task=" + t), otherTask);
  await typed("zzzzqq");
  if (!/No model in the atlas/.test(await page.textContent("#search-results"))) fail("a name nobody has should say so");
  if (!(await page.$('#shortlist .empty [data-drop="q"]'))) fail("empty state should offer to clear the search");
  await page.click('#shortlist .empty [data-drop="q"]');
  if (page.url().includes("find=") || (await page.inputValue("#search"))) fail("clearing the search should empty the box and the link");
  await typed("speech to text");
  if (!(await page.$('#search-results [data-go-task="speech.asr"]'))) fail("everyday task words should lead to the task");
  await typed("");
  // The matcher and dates on their own.
  const bad = await page.evaluate(() => {
    const S = window.ATLAS_SEARCH, hit = (q, id, fam) => S.matcher(q)(id, fam || "") > 0, out = [];
    const want = [["qwen 3", "Qwen/Qwen3-4B", 1], ["qwen 3 4b", "Qwen/Qwen3-4B", 1], ["qwen 3", "Qwen/Qwen2.5-32B", 0], ["4b", "x/foo-14b", 0], ["gpt2", "a/GPT-2-small", 1],
      ["meta", "facebook/opt-125m", 1], ["llama 3.2 1b", "meta-llama/Llama-3.2-1B", 1], ["c++ (", "a/b", 0], ["smol lm", "h/SmolLM2-135M", 1]];
    for (const [q, id, w] of want) if (hit(q, id) !== !!w) out.push(`${q} / ${id}`);
    if (S.sinceDate("3m", "2026-05-31T00:00:00Z") !== "2026-02-28") out.push("sinceDate " + S.sinceDate("3m", "2026-05-31"));
    if (S.didYouMean("mistrel", [{ id: "mistralai/Mistral-7B", fam: "Mistral" }, { id: "x/mistral-b", fam: "Mistral" }]) !== "mistral") out.push("didYouMean");
    return out;
  });
  if (bad.length) fail("name matching: " + bad.join("; "));
  // Size, date and sort: a shared link restores each one, chips take them off, and a link without them resets them.
  await page.goto(`http://localhost:${port}/#task=${here}&hw=all&size=tiny&since=12m&sort=new`);
  await page.waitForFunction(() => document.getElementById("size").value === "tiny");
  if ((await page.inputValue("#since")) !== "12m" || (await page.inputValue("#sort")) !== "new") fail("link should restore size, date and sort");
  await page.click('#chips [data-drop="size"]');
  if (page.url().includes("size=") || (await page.inputValue("#size"))) fail("chip should remove its filter");
  await page.goto(`http://localhost:${port}/#task=${here}&hw=all`);
  await page.waitForFunction(() => document.getElementById("since").value === "");
  if (await page.isVisible("#chips")) fail("a link without filters should show no chips");
  await page.selectOption("#sort", "size");
  if (!page.url().includes("sort=size")) fail("sort should be kept in the URL");
  await page.selectOption("#sort", "quality");
  // Area switch.
  await page.click('#areas button[data-area="speech"]');
  const sub = await page.$eval('#areas input[name="task"]:checked', (i) => i.value);
  if (!sub.startsWith("speech.")) fail("area tab did not switch: " + sub);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  await page.goto(`http://localhost:${port}/#task=text.chat`);
  await page.waitForSelector("#matrix thead th", { state: "attached" });
  await page.screenshot({ path: process.env.SHOT || "/tmp/atlas.png", fullPage: true });
  // Sun/moon toggle switches the theme and remembers it across pages.
  const theme0 = await page.getAttribute("html", "data-theme");
  await page.click("#theme-toggle");
  const theme1 = await page.getAttribute("html", "data-theme");
  if (!theme1 || theme1 === theme0) fail(`theme toggle did not switch (${theme0} -> ${theme1})`);
  await page.goto(`http://localhost:${port}/about.html`);
  if ((await page.getAttribute("html", "data-theme")) !== theme1) fail("theme choice should carry to other pages");
  await page.goto(`http://localhost:${port}/#task=text.chat`);
  await page.waitForSelector("#matrix thead th", { state: "attached" });
  // Guide links (#q=tier,task,lic) set the sidebar.
  await page.goto(`http://localhost:${port}/#q=cpu_4c_8g,speech.asr,commercial`);
  await page.waitForSelector("#matrix thead th, #matrix td", { state: "attached" });
  if ((await page.$eval('#areas input[name="task"]:checked', (i) => i.value)) !== "speech.asr" || (await hwVal()) !== "cpu_4c_8g") fail("#q= should set task and device");
  if ((await page.$eval("#lic-use input:checked", (i) => i.value)) !== "commercial_ab") fail("#q=...,commercial should pick license tier A or B");
  await page.setViewportSize({ width: 375, height: 800 });
  if (await page.isVisible("#filters")) fail("filters should fold behind a button on a phone");
  await page.click("#filters-toggle");
  if (!(await page.isVisible("#filters"))) fail("filters button should open the filters");
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal page scroll at phone width: " + sw);
  // The edge bound comes from meta.json (taxonomy edge.max_params), not from code.
  const eb = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await eb.route(/\/data\/meta\.json$/, async (r) => { const res = await r.fetch(); const j = await res.json(); j.edge = { ...(j.edge || {}), max_params: 1e10, full_ladder_max_params: 4e9, fit_tiers: ["cpu_4c_16g"] }; r.fulfill({ response: res, json: j }); });
  await eb.goto(`http://localhost:${port}/about.html`);
  await eb.waitForSelector("#coverage .viz-wrap svg line.edge", { state: "attached" });
  const ebText = await eb.$$eval(".edge-max", (e) => e.map((x) => x.textContent));
  const ebLabel = await eb.textContent("#coverage .viz-wrap svg");
  // A fit-tier edge set: copy gives the practical 4-bit size, never "up to 10B".
  if (!ebText.length || ebText.some((t) => !/about 9B parameters at 4-bit/.test(t))) fail("edge copy should follow meta.json fit tiers: " + ebText);
  if (!/16 GB ceiling, 10B/.test(ebLabel) || !/all quant levels to 4B/.test(ebLabel)) fail("coverage chart should mark the 16 GB ceiling and the full-ladder bound");
  const ebLines = await eb.$$eval("#coverage .viz-wrap svg line.edge", (l) => l.length);
  if (ebLines !== 2) fail("expected two edge lines, got " + ebLines);
  await eb.close();
  // Smoke test on the real snapshot when one is committed.
  if (existsSync(path.join(root, "site/data/atlas.json"))) {
    const real = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    const errs = [];
    real.on("pageerror", (e) => errs.push(e.message));
    await real.goto(`http://localhost:${port}/`);
    await real.waitForSelector("#matrix tbody tr th", { state: "attached", timeout: 60000 });
    if (await real.isVisible("#sample-banner")) fail("real snapshot present but sample banner shown");
    const defTask = await real.$eval('#areas input[name="task"]:checked', (i) => i.value);
    if (defTask !== "text.chat") fail("default task should be text.chat (taxonomy order), got " + defTask);
    const n = await real.$$eval("#matrix tbody tr", (r) => r.length);
    console.log("real snapshot:", await real.textContent("#snapshot"), "rows shown:", n);
    if (errs.length) fail("page errors on real data: " + errs.join(" | "));
  }
  // Measured results page on a small synthetic measured.json (same columns as tools/split_atlas.py).
  {
    const mp = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    const merrs = [];
    mp.on("pageerror", (e) => merrs.push(e.message));
    const head = ["model_id", "variant", "sub_area", "params_total", "license_tier"];
    const fx = {
      generated_at: "2026-12-04T00:00:00Z",
      references: [{ sub_area: "speech.asr", metric: "librispeech_clean_wer", model_id: "t/asr-a", reference_scope: "measured_edge", as_of: "2026-12-01", frontier: "edge" }],
      speed: { columns: head.concat(["tier", "metric", "value", "std", "n_repeats", "machine_id", "hardware", "backend"]), rows: [
        ["t/llm-a", "Q4_K_M", "text.chat", 6e8, "A", "cpu_4c_16g", "gen_tok_s", 60.5, 0.4, 3, "gh_ubuntu_x64_4c", "EPYC", "llama_cpp_cpu"],
        ["t/llm-b", "Q4_K_M", "text.chat", 3e9, "B", "cpu_4c_16g", "gen_tok_s", 14.2, 0.2, 3, "gh_ubuntu_x64_4c", "EPYC", "llama_cpp_cpu"],
        ["t/llm-b", "Q8_0", "text.chat", 3e9, "B", "cpu_4c_16g", "gen_tok_s", 9.1, 0.1, 3, "gh_ubuntu_x64_4c", "EPYC", "llama_cpp_cpu"]] },
      quality: { columns: head.concat(["metric", "value", "unit", "higher_is_better", "norm_score", "settings", "as_of"]), rows: [
        ["t/asr-a", "f32", "speech.asr", 1e9, "A", "librispeech_clean_wer", 0.02, "wer", false, 100, "500 utts", "2026-12-01"],
        ["t/asr-b", "f32", "speech.asr", 2e8, "D", "librispeech_clean_wer", 0.04, "wer", false, 50, "500 utts", "2026-12-01"]] },
      retention: { columns: head.concat(["bits_per_weight", "retained_pct", "evidence_level", "vs", "metric"]), rows: [
        ["t/llm-a", "Q8_0", "text.chat", 6e8, "A", 8.5, 100, "MEASURED", "t/llm-a::bf16", "m"],
        ["t/llm-a", "Q4_K_M", "text.chat", 6e8, "A", 4.9, 97, "MEASURED", "t/llm-a::bf16", "m"],
        ["t/llm-a", "Q2_K", "text.chat", 6e8, "A", 2.6, 40, "MEASURED", "t/llm-a::bf16", "m"],
        ["t/llm-c", "Q4_K_M", "text.chat", 1e9, "A", 4.9, 95, "PREDICTED", "t/llm-c::bf16", "m"]] },
    };
    await mp.route(/\/data\/atlas\/measured\.json$/, (r) => r.fulfill({ json: fx }));
    await mp.goto(`http://localhost:${port}/measured.html`);
    await mp.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
    await mp.waitForSelector("#speed .viz-wrap svg circle", { state: "attached" });
    const nPts = await mp.$$eval("#speed .viz-wrap svg .pt", (e) => e.length);
    if (nPts !== 2) fail("speed chart should plot the 2 Q4_K_M points by default, got " + nPts);
    const nErr = await mp.$$eval("#speed .viz-wrap svg .err", (e) => e.length);
    if (nErr !== 2) fail("speed chart should draw an error bar per point, got " + nErr);
    await mp.selectOption("#speed select.v", "*");
    if ((await mp.$$eval("#speed .viz-wrap svg .pt", (e) => e.length)) !== 3) fail("'All' quantizations should plot 3 points");
    if ((await mp.$$eval("#retention .viz-wrap svg path.rline", (e) => e.length)) !== 1) fail("retention chart should draw one MEASURED line");
    if ((await mp.$$eval("#retention .viz-wrap svg .pt.e", (e) => e.length)) !== 0) fail("PREDICTED points should be off by default");
    await mp.check("#retention input.est");
    if ((await mp.$$eval("#retention .viz-wrap svg .pt.e", (e) => e.length)) !== 1) fail("PREDICTED toggle should add hollow points");
    const q = await mp.textContent("#quality");
    if (!/lower is better/.test(q) || !/t\/asr-a/.test(q)) fail("quality table should list ASR rows, lower-is-better");
    const firstRow = await mp.textContent("#quality tbody tr td:nth-child(2)");
    if (!/asr-a/.test(firstRow)) fail("best measured model should rank first, got " + firstRow);
    if (/evaluated/i.test(await mp.textContent("main"))) fail("the Measured page must not call models 'evaluated'");
    await mp.setViewportSize({ width: 375, height: 800 });
    await mp.waitForTimeout(200);
    const msw = await mp.evaluate(() => document.documentElement.scrollWidth);
    if (msw > 375) fail("measured page scrolls horizontally at phone width: " + msw);
    if (merrs.length) fail("measured page errors: " + merrs.join(" | "));
    await mp.close();
  }
  // Under the picks: how many newer models are untested, on the real snapshot when there is one.
  if (existsSync(path.join(root, "site/data/atlas.json"))) {
    const np = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await np.goto(`http://localhost:${port}/#task=text.chat&hw=cpu_4c_16g`);
    await np.waitForSelector("#shortlist .pick");
    const t = await np.$(".untested") && await np.textContent(".untested");
    if (t) {
      if (!/on Hugging Face since [A-Z][a-z]{2} \d{4}/.test(t) || !/no score for this task yet/.test(t)) fail("the note should give the date and say the newer models are untested: " + t);
      await np.click("[data-newest]");
      if (!np.url().includes("sort=new") || !(await np.$eval("#all-models", (e) => e.open))) fail("the button should list the newest models first");
      if (await np.$(".untested")) fail("the note belongs to the best-score order only");
    } else fail("chat on a 16 GB PC should mention newer untested models");
    await np.close();
  }
  // Small models the test could not tell apart from the best one: badge, and a note that states the difference.
  {
    const cp = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await cp.goto(`http://localhost:${port}/`);
    const got = await cp.evaluate(async () => {
      const real = window.fetch;
      const fx = { "speech.asr": { metric: "librispeech_clean_wer", items: 500, best: "o/big", close: [{ id: "o/small", times_smaller: 4, worse_by: 0.21, ci: [-0.1, 0.5] }] } };
      window.fetch = async () => new Response(JSON.stringify(fx));
      const s = document.createElement("script"); s.src = "closecalls.js";
      await new Promise((r) => { s.onload = r; document.head.append(s); });
      await window.ATLAS_CLOSE.ready; window.fetch = real;
      const C = window.ATLAS_CLOSE, link = (id) => "model.html?id=" + id;
      return { small: C.badge("speech.asr", "o/small"), big: C.badge("speech.asr", "o/big"), other: C.badge("text.chat", "o/small"),
        note: C.note("speech.asr", ["o/big", "o/small"], link), hidden: C.note("speech.asr", ["o/big"], link) };
    });
    if (!/close-call/.test(got.small) || !/English test/.test(got.small) || got.big || got.other) fail("only the small model that ties gets the badge");
    if (!/4 times smaller than big/.test(got.note) || !/0\.2 more wrong words/.test(got.note) || !/does not prove/.test(got.note) || !/LibriSpeech/.test(got.note) || !/other languages/.test(got.note)) fail("the note should give the size, the difference and the limit");
    if (got.hidden) fail("no note when the small model is filtered out");
    await cp.close();
  }
  console.log(process.exitCode ? "atlas offline test FAILED" : "atlas offline test passed");
} finally { await browser.close(); srv.kill(); }
