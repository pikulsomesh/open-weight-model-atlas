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
  await page.goto(`http://localhost:${port}/`);
  await page.waitForSelector("#matrix thead th");
  if (await page.isHidden("#sample-banner")) fail("sample banner should show when atlas.json is missing");
  // Columns = compute tiers, rows = models.
  const nTiers = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).tiers.length);
  const cols = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (cols !== nTiers) fail(`expected ${nTiers} compute-tier columns, got ${cols}`);
  const nRows = () => page.$$eval("#matrix tbody tr", (r) => r.length);
  const rows = await nRows();
  if (rows < 2) fail("expected models as rows, got " + rows);
  await page.check("#show-large");
  const rowsAll = await nRows();
  if (!(rowsAll > rows)) fail("show-large should add reference rows");
  await page.uncheck('#lic-boxes input[value="D"]');
  const rows2 = await nRows();
  if (!(rows2 < rowsAll)) fail("license filter did not remove a row");
  if (!page.url().includes("lic=")) fail("filters should be kept in the URL");
  // Cell detail.
  await page.click("#matrix td[data-cell]");
  await page.waitForSelector("#detail:not([hidden])");
  const d = await page.textContent("#detail");
  if (!/not legal advice/i.test(d)) fail("detail must say not legal advice");
  // Area switch.
  await page.click('#areas button[data-area="speech"]');
  const sub = await page.inputValue("#sub-area");
  if (!sub.startsWith("speech.")) fail("area tab did not switch: " + sub);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  await page.goto(`http://localhost:${port}/#task=text.chat`);
  await page.waitForSelector("#matrix thead th");
  await page.screenshot({ path: process.env.SHOT || "/tmp/atlas.png", fullPage: true });
  await page.setViewportSize({ width: 375, height: 800 });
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
    await real.waitForSelector("#matrix tbody tr th", { timeout: 60000 });
    if (await real.isVisible("#sample-banner")) fail("real snapshot present but sample banner shown");
    const defTask = await real.inputValue("#sub-area");
    if (defTask !== "text.chat") fail("default task should be text.chat (taxonomy order), got " + defTask);
    const n = await real.$$eval("#matrix tbody tr", (r) => r.length);
    console.log("real snapshot:", await real.textContent("#snapshot"), "rows shown:", n);
    if (errs.length) fail("page errors on real data: " + errs.join(" | "));
  }
  console.log(process.exitCode ? "atlas offline test FAILED" : "atlas offline test passed");
} finally { await browser.close(); srv.kill(); }
