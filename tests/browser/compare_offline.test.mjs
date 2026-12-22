// Offline test for site/compare.html, its ranking rules and the Compare buttons on the home page.
// Uses the fictitious sample atlas, not the snapshot. Run: node tests/browser/compare_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import { readFileSync } from "node:fs";
import path from "node:path";
import vm from "node:vm";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const eq = (a, b, m) => { if (JSON.stringify(a) !== JSON.stringify(b)) fail(`${m}: got ${JSON.stringify(a)}, want ${JSON.stringify(b)}`); };

// ---- rules (no browser) ----
const ctx = { window: {} };
vm.runInNewContext(readFileSync(path.join(root, "site/compare_rules.js"), "utf8"), ctx);
const R = ctx.window.ATLAS_RULES;
const s = (value, x = {}) => ({ metric: "ifeval", value, unit: "fraction", higher_is_better: true, evidence_level: "PUBLISHED", settings: "harness; chat template on", ...x });
const marks = (...a) => R.judgeScores(a).marks;
eq(marks(s(0.9), s(0.5)), ["best", ""], "clear lead");
eq(marks(s(0.75), s(0.74)), ["level", "level"], "a gap inside the margin of error is no clear lead");
eq(marks(s(0.80), s(0.75)), ["best", ""], "ranges that touch can still be a clear gap");
const ocr = (v) => s(v, { metric: "ocrbench", unit: "points_0_1000" });
eq(marks(ocr(828), ocr(831)), ["level", "level"], "3 of 1,000 questions is no lead");
const own = (v, x) => s(v, { metric: "x_ndcg", unit: "ndcg", evidence_level: "MEASURED", ...x });
eq(marks(own(0.7, { ci95: [0.65, 0.75] }), own(0.69, { ci95: [0.64, 0.74] })), ["level", "level"], "ci95 field is used");
const paired = (d) => R.judgeScores([own(0.7, { ci95: [0.65, 0.75] }), own(0.69, { ci95: [0.64, 0.74] })], (i) => (i === 0 ? d : [-d[1], -d[0]])).marks;
eq(paired([0.002, 0.02]), ["best", ""], "item-by-item result wins over separate margins");
eq(paired([-0.002, 0.02]), ["level", "level"], "item-by-item interval includes zero");
eq(marks(s(0.9), s(50, { unit: "percent" })), ["best", ""], "fraction and percent line up");
eq(marks(s(0.9), s(0.5, { evidence_level: "MEASURED" })), ["", ""], "evidence levels never mix");
eq(marks(s(0.9), s(0.5, { settings: "harness; chat template off" })), ["", ""], "different settings are not ranked");
eq(marks(s(0.9, { settings: "self-reported (model card)" }), s(0.5, { settings: "self-reported (model card)" })), ["", ""], "self-reported is not ranked");
eq(marks(s(0.9, { settings: "harness; precision bfloat16" }), s(0.5, { settings: "harness; precision float16" })), ["best", ""], "model precision is not a test setting");
eq(marks(s(0.9), null), ["", ""], "one score is not a contest");
const wer = (v) => s(v, { metric: "x_wer", higher_is_better: false, evidence_level: "MEASURED" });
eq(marks(wer(0.05), wer(0.02)), ["", "best"], "lower is better");
if (!R.judgeScores([wer(0.05), wer(0.02)]).unsure) fail("a lead without a known margin needs a note");
const elo = (v, lo, hi) => s(v, { metric: "lmarena_text", unit: "elo", settings: `arena; 95% CI [${lo}, ${hi}]; votes 10` });
eq(marks(elo(1200, 1190, 1210), elo(1205, 1195, 1215)), ["level", "level"], "arena ranges overlap");
eq(marks(elo(1200, 1190, 1210), elo(1300, 1290, 1310)), ["", "best"], "arena ranges apart");
const sp = (value, metric = "gen_tok_s", evidence_level = "MEASURED") => ({ value, metric, evidence_level });
eq(R.judgeSpeed([sp(20), sp(10)]).marks, ["best", ""], "faster");
eq(R.judgeSpeed([sp(12), sp(10)]).marks, ["level", "level"], "speed gap within runner noise");
eq(R.judgeSpeed([sp(20), sp(10, "gen_tok_s", "PREDICTED")]).marks, ["", ""], "measured and predicted speeds never rank");
eq(R.judgeSpeed([sp(20), sp(10, "rtfx")]).marks, ["", ""], "units never mix");
eq(R.judgeSpeed([sp(20, "s_per_image"), sp(10, "s_per_image")]).marks, ["", "best"], "seconds: lower is faster");

// ---- page ----
const port = 9120 + Math.floor(Math.random() * 60);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const browser = await chromium.launch();
try {
  const c = await browser.newContext({ viewport: { width: 1100, height: 900 } });
  await c.route(/\/data\/(atlas(\.json|\/)|models\/)/, (r) => r.fulfill({ status: 404, body: "" })); // sample data only
  const page = await c.newPage(), errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  const U = `http://localhost:${port}/`;
  const sample = JSON.parse(readFileSync(path.join(root, "site/data/sample_atlas.json"), "utf8"));
  const chat = [...new Set(sample.records.filter((r) => r.sub_area === "text.chat").map((r) => r.model_id))];
  const [a, b] = chat, x = [...new Set(sample.records.map((r) => r.model_id))];
  // Empty page: no table, examples offered.
  await page.goto(U + "compare.html");
  await page.waitForSelector("#cmp-examples a");
  if (await page.isVisible("#cmp-result")) fail("no table before a model is picked");
  // Add two models by keyboard from the search box.
  for (const id of [a, b]) {
    await page.fill("#cmp-q", id.split("/")[1]);
    await page.waitForSelector("#cmp-list li[data-i]");
    await page.press("#cmp-q", "ArrowDown");
    if ((await page.getAttribute("#cmp-q", "aria-activedescendant")) !== "cmp-o0") fail("arrow key should mark the first result");
    await page.press("#cmp-q", "Enter");
    await page.waitForFunction((n) => [...document.querySelectorAll("#cmp-table thead th")].some((t) => t.textContent.includes(n)), id.split("/")[1]);
  }
  if (!page.url().includes("#m=" + a + "," + b + "&hw=")) fail("models and device should be in the link: " + page.url());
  const text = await page.innerText("#cmp-table");
  for (const w of ["Memory it needs", "Speed", "Released", "Quality on the same tests", "not legal advice"]) if (!text.includes(w)) fail("table lacks " + w);
  if (!/PUBLISHED|MEASURED|PREDICTED/.test(text)) fail("evidence levels should show");
  const widths = await page.$$eval("#cmp-table tbody tr", (t) => t.map((r) => [...r.cells].reduce((n, d) => n + d.colSpan, 0)));
  if (widths.some((w) => w !== 3)) fail("every row needs one cell per model: " + widths);
  // The link alone reopens the same view, in a fresh tab without session state.
  await page.selectOption("#cmp-hw", "apple_16g");
  const link = page.url();
  const c2 = await browser.newContext({ viewport: { width: 375, height: 800 } });
  await c2.route(/\/data\/(atlas(\.json|\/)|models\/)/, (r) => r.fulfill({ status: 404, body: "" }));
  const p2 = await c2.newPage(); p2.on("pageerror", (e) => errors.push(e.message));
  await p2.goto(link);
  await p2.waitForSelector("#cmp-table tbody tr");
  if ((await p2.$$("#cmp-table thead th")).length !== 2 || (await p2.inputValue("#cmp-hw")) !== "apple_16g") fail("shared link should restore models and device");
  const sw = await p2.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("page scrolls sideways at phone width: " + sw);
  // Unknown ids, markup in the link and more than four models are handled.
  await p2.goto(U + "compare.html#m=" + [a, "no/such<img src=x onerror=boom()>"].map(encodeURIComponent).join(","));
  await p2.waitForFunction(() => /Not in the atlas/.test(document.getElementById("cmp-msg").textContent));
  if (await p2.$("#cmp-msg img, #cmp-table img")) fail("link text must be escaped");
  if (x.length > 4) {
    await p2.goto(U + "compare.html#m=" + x.slice(0, 5).map(encodeURIComponent).join(","));
    await p2.waitForFunction(() => document.querySelectorAll("#cmp-table thead th").length === 4);
    if (!(await p2.isDisabled("#cmp-q"))) fail("search should be off at four models");
  }
  await c2.close();
  // Remove a model.
  await page.click('#cmp-table [data-remove="0"]');
  await page.waitForFunction(() => document.querySelectorAll("#cmp-table thead th").length === 1);
  // Home page: Compare buttons fill the bar, which links here with device and task.
  await page.goto(U + "#task=text.chat&hw=all");
  await page.waitForSelector("#matrix [data-compare]");
  await page.click(".cmp-tray [data-clear]");
  if (await page.isVisible(".cmp-tray")) fail("Clear should hide the bar");
  const btns = page.locator("#matrix [data-compare]");
  await btns.nth(0).click(); await btns.nth(1).click();
  if ((await btns.nth(0).getAttribute("aria-pressed")) !== "true") fail("picked button should be pressed");
  await page.click(".cmp-tray a.btn-primary");
  await page.waitForFunction(() => document.querySelectorAll("#cmp-table thead th").length === 2);
  if (!page.url().includes("task=text.chat")) fail("task should carry over from the home page");
  if (errors.length) fail("page errors: " + errors.join(" | "));
  if (process.env.SHOT) await page.screenshot({ path: process.env.SHOT, fullPage: true });
  console.log(process.exitCode ? "compare offline test FAILED" : "compare offline test passed");
} finally { await browser.close(); srv.kill(); }
