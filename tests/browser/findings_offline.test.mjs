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
  await page.waitForSelector(".cu-chart svg");
  const d = await page.evaluate(async () => (await fetch("data/catchup.json")).json());
  const rows = await page.$$eval("#cu-table tbody tr", (r) => r.length);
  if (rows !== d.metrics.length) fail(`table rows ${rows} != metrics ${d.metrics.length}`);
  const charts = await page.$$eval(".cu-chart", (c) => c.length);
  if (charts !== d.metrics.filter((m) => m.points.length).length) fail("one chart per benchmark with points");
  // Every chart has both frontier lines where data exists, and a table view.
  const bad = await page.$$eval(".cu-chart", (c) => c.filter((f) => !f.querySelector("path.fr-all") || !f.querySelector("details table, details p")).length);
  if (bad) fail(bad + " charts lack a frontier line or table view");
  const tiles = await page.$$eval("#cu-tiles .tile", (t) => t.length);
  if (tiles < 2) fail("expected headline tiles");
  if (!/findings\.html/.test(await page.getAttribute("nav a[aria-current]", "href"))) fail("nav should mark Findings");
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "findings offline test FAILED" : "findings offline test passed");
} finally { await browser.close(); srv.kill(); }
