// Offline test for site/speeds.html (speed test and user-reported speeds). Run: node tests/browser/speeds_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 9005 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const row = { cpu: "Apple M2", gpu: "Apple M2 GPU", ram: 16, backend: "llama_cpp_metal", model: "Qwen/Qwen3-4B", quant: "Q4_K_M", gb: 2.5,
  read: 281, write: 27.2, write_after_4096: null, range: [25.1, 29.3], reports: 2, latest: "2026-12-21" };
const full = { evidence_level: "USER-REPORTED", reports: 3, rows: [row,
  { ...row, cpu: "Example <b>CPU</b>", gpu: null, ram: 8, backend: "llama_cpp_cpu", write: 5.04, read: 20, range: null, reports: 1 }] };
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  let data = { evidence_level: "USER-REPORTED", reports: 0, rows: [] };
  await page.route("**/data/user_speeds.json", (r) => r.fulfill({ json: data }));
  const open = () => page.goto(`http://localhost:${port}/speeds.html`);

  await open();
  await page.waitForSelector("#empty:not([hidden])");
  if (await page.isVisible("#table")) fail("no table without reports");
  await page.click('[data-os="win"]');
  const win = await page.textContent("#cmd");
  if (!win.startsWith("curl.exe -LO https://raw.githubusercontent.com/") || !win.endsWith("/main/speedtest/atlas_speedtest.py\npy atlas_speedtest.py")) fail("Windows command: " + win);
  await page.click('[data-os="unix"]');
  if (!(await page.textContent("#cmd")).endsWith("python3 atlas_speedtest.py")) fail("Mac and Linux command");

  data = full;
  await open();
  await page.waitForSelector("table.speeds tbody tr");
  if ((await page.$$("table.speeds tbody tr")).length !== 2) fail("two rows expected");
  if (!/USER-REPORTED/.test(await page.textContent("#reported h2"))) fail("the table must carry the USER-REPORTED label");
  if (await page.$("table.speeds .ev.measured")) fail("user reports must not look MEASURED");
  if (await page.$("table.speeds tbody b")) fail("hardware names must be escaped");
  await page.fill("#q", "m2 qwen");
  if ((await page.$$("table.speeds tbody tr")).length !== 1) fail("search should keep one row");
  if (process.env.SHOT) await page.screenshot({ path: process.env.SHOT, fullPage: true });
  for (const width of [320, 390, 768]) {
    await page.setViewportSize({ width, height: 800 });
    const sw = await page.evaluate(() => document.documentElement.scrollWidth);
    if (sw > width) fail(`sideways scroll at ${width}: ${sw}`);
  }
  await page.route("**/config.js", (r) => r.fulfill({ path: path.join(root, "site/config.anonymous.js") }));
  await open();
  if (await page.isVisible("#run")) fail("the anonymous copy must not show the source address");
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "speeds offline test FAILED" : "speeds offline test passed");
} finally { await browser.close(); srv.kill(); }
