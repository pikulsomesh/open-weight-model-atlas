// Offline test for the atlas page (site/index.html) on the sample data.
// Run: node tests/browser/atlas_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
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
  await page.goto(`http://localhost:${port}/`);
  await page.waitForSelector("#matrix thead th");
  if (await page.isHidden("#sample-banner")) fail("sample banner should show when atlas.json is missing");
  const rows = await page.$$eval("#matrix tbody tr", (r) => r.length);
  const nTiers = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).tiers.length);
  if (rows !== nTiers) fail(`expected ${nTiers} compute-tier rows, got ${rows}`);
  const cols = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (cols < 2) fail("expected models as columns, got " + cols);
  // License filter removes tier D/E models.
  await page.check("#show-large");
  const colsAll = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (!(colsAll > cols)) fail("show-large should add reference columns");
  await page.uncheck('#lic-boxes input[value="D"]');
  const cols2 = await page.$$eval("#matrix thead th", (t) => t.length - 1);
  if (!(cols2 < colsAll)) fail("license filter did not remove a column");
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
  console.log(process.exitCode ? "atlas offline test FAILED" : "atlas offline test passed");
} finally { await browser.close(); srv.kill(); }
