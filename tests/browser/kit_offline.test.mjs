// Offline test for site/kit.html ("What your device can run"). Run: node tests/browser/kit_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 8965 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`http://localhost:${port}/kit.html`);
  await page.waitForSelector("table.kit tbody tr");
  const fit = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).edge?.fit_tiers?.[0]);
  if (fit && (await page.inputValue("#tier")) !== fit) fail("default device should be the edge fit tier " + fit);
  const rows16 = await page.$$eval("table.kit tbody tr", (r) => r.length);
  await page.selectOption("#tier", "sbc_4g");
  const rowsPi = await page.$$eval("table.kit tbody tr", (r) => r.length);
  if (!(rowsPi <= rows16)) fail(`a 4 GB board should not cover more tasks than 16 GB (${rowsPi} vs ${rows16})`);
  if (!/tier=sbc_4g/.test(page.url())) fail("hash should carry the tier");
  await page.selectOption("#lic", "any");
  const lics = await page.$$eval("table.kit .lic-code", (e) => e.map((x) => x.textContent));
  await page.selectOption("#lic", "commercial");
  const licC = await page.$$eval("table.kit .lic-code", (e) => e.map((x) => x.textContent));
  if (licC.some((l) => !["A", "B"].includes(l))) fail("commercial filter shows tier " + licC.join(","));
  if (!lics.length) fail("no license badges");
  if (!/atlas-local profile --tier sbc_4g/.test(await page.textContent("#cmd"))) fail("command should name the tier");
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "kit offline test FAILED" : "kit offline test passed");
} finally { await browser.close(); srv.kill(); }
