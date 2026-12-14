// Offline test for site/findings.html (edge catch-up). Run: node tests/browser/findings_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 9045 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`http://localhost:${port}/findings.html`);
  // Sections are folded questions; open them all to check every chart and table.
  await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  await page.waitForSelector(".cu-chart svg");
  const d = await page.evaluate(async () => (await fetch("data/catchup.json")).json());
  const rows = await page.$$eval("#cu-table tbody tr", (r) => r.length);
  if (rows !== d.metrics.length) fail(`table rows ${rows} != metrics ${d.metrics.length}`);
  const charts = await page.$$eval("#cu-charts .cu-chart", (c) => c.length);
  if (charts !== d.metrics.filter((m) => m.points.length).length) fail("one chart per benchmark with points");
  // Every chart has both frontier lines where data exists, and a table view.
  const bad = await page.$$eval("#cu-charts .cu-chart", (c) => c.filter((f) => !f.querySelector("path.fr-all") || !f.querySelector("details table, details p")).length);
  if (bad) fail(bad + " charts lack a frontier line or table view");
  const tiles = await page.$$eval("#cu-tiles .tile", (t) => t.length);
  if (tiles < 2) fail("expected headline tiles");
  if (!(await page.$("nav a[href=\"about.html\"]"))) fail("nav should link Research");
  // Pareto: chart redraws per benchmark; joint-front points match the data.
  await page.waitForSelector("#par-chart svg");
  const par = await page.evaluate(async () => (await fetch("data/pareto.json")).json());
  if ((await page.$$eval("#par-table tbody tr", (r) => r.length)) !== par.metrics.length) fail("one Pareto row per benchmark");
  for (const m of par.metrics.slice(0, 3)) {
    await page.selectOption("#par-metric", m.metric);
    const n = await page.$$eval("#par-chart circle.pt-front", (c) => c.length);
    const want = m.points.filter((p) => p[5] && p[2] > 0).length;
    if (n !== want) fail(`${m.metric}: ${n} front points drawn, ${want} in data`);
  }
  // Family effects: three charts with marks and tooltips.
  for (const id of ["fam-text-chart", "fam-emb-chart", "fam-asr-chart"]) {
    const n = await page.$$eval(`#${id} svg title`, (t) => t.length);
    if (!n) fail(id + " has no marks");
  }
  // Retrospective: heatmap rows and month columns from the data.
  const rt = await page.evaluate(async () => (await fetch("data/retro.json")).json());
  const hrows = await page.$$eval("#retro-prog tbody tr", (r) => r.length);
  if (hrows !== rt.rows.length) fail(`progress heatmap rows ${hrows} != ${rt.rows.length}`);
  const cols = await page.$$eval("#retro-prog tbody tr:first-child td", (c) => c.length);
  if (cols !== rt.months.length) fail(`heatmap columns ${cols} != months ${rt.months.length}`);
  if (!(await page.$$eval("#retro-bars svg rect", (r) => r.length))) fail("no monthly bars");
  // Router: tiles, both bar charts and the config table from router.json.
  await page.waitForSelector("#rt-mem-chart svg");
  const rj = await page.evaluate(async () => (await fetch("data/router.json")).json());
  if ((await page.$$eval("#rt-tiles .tile", (t) => t.length)) < 3) fail("router tiles missing");
  if ((await page.$$eval("#rt-mem-chart svg rect", (r) => r.length)) !== 4) fail("expected 4 handoff bars");
  if ((await page.$$eval("#rt-configs tbody tr", (r) => r.length)) !== rj.configs.length) fail("one row per router config");
  if (!(await page.$$eval("#rt-caveats li", (l) => l.length))) fail("router caveats missing");
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "findings offline test FAILED" : "findings offline test passed");
} finally { await browser.close(); srv.kill(); }
