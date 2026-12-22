// Offline test for the counts shown on the site (counts.js, evidence.js). Run: node tests/browser/counts_offline.test.mjs
// Computes site/data/counts.json (git-ignored) from the committed atlas first, as the site build does.
import { createRequire } from "node:module";
import { spawn, execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
execFileSync("python3", [path.join(root, "tools/atlas_counts.py")], { stdio: "inherit" });
const c = JSON.parse(readFileSync(path.join(root, "site/data/counts.json"), "utf8")), t = c.totals;
const n = (x) => x.toLocaleString("en-US");
const port = 9105 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`http://localhost:${port}/about.html#coverage-sec`);
  await page.waitForSelector("#counts .count-steps");
  if (!(await page.$eval("#coverage-sec", (d) => d.open))) fail("#coverage-sec link should open the section");
  const text = await page.$eval("#counts", (e) => e.textContent);
  for (const k of ["models", "small_models", "reference_models", "quantized_files"]) if (!text.includes(n(t[k]))) fail(`${k} missing from the counts section`);
  if ((await page.$$eval(".count-steps li", (l) => l.length)) !== c.funnel.length) fail("one line per step");
  await page.evaluate(() => document.querySelectorAll("#counts details").forEach((d) => (d.open = true)));
  const rows = await page.$$eval("#counts tbody tr", (r) => r.length);
  const want = c.tasks.length + c.devices.length + (c.larger_machines?.machines.length || 0) + (c.extra_tasks?.tasks.length || 0) + c.kinds.length + c.licenses.length + c.sizes.length + c.years.length + Object.keys(c.file_bits).length + Object.values(t).filter((v) => v != null).length;
  if (rows !== want) fail(`${rows} table rows, expected ${want}`);
  if (!(await page.$eval("#counts", (e) => e.textContent)).includes("Laptop or PC, 16 GB")) fail("devices should have their plain names");
  await page.waitForSelector("#coverage svg .hist", { state: "attached" });
  if (process.env.SHOT) await page.screenshot({ path: process.env.SHOT, fullPage: true });
  await page.setViewportSize({ width: 375, height: 800 });
  const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  if (over > 1) fail(`about.html is ${over}px too wide on a phone`);
  if (process.env.SHOT) { await page.evaluate(() => document.querySelectorAll("#counts details").forEach((d, i) => (d.open = i === 0))); await page.screenshot({ path: process.env.SHOT.replace(".png", "_phone.png"), fullPage: true }); }
  await page.goto(`http://localhost:${port}/measured.html`);
  await page.waitForSelector("#evidence li", { state: "attached" });
  if (!(await page.$eval("#evidence", (e) => e.textContent)).includes(n(t.speed_measured))) fail("measured page should show the timed models");
  await page.goto(`http://localhost:${port}/index.html`);
  await page.waitForFunction(() => document.querySelector('[data-count="models"]').textContent);
  if ((await page.$eval('[data-count="quantized_files"]', (e) => e.textContent)) !== n(t.quantized_files)) fail("footer count");
  if (errors.length) fail("page errors: " + errors.join("; "));
} finally { await browser.close(); srv.kill(); }
if (!process.exitCode) console.log("counts_offline: ok");
