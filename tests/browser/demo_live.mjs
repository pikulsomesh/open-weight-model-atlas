// Live browser test of site/demo with real models (needs internet).
// Loads every demo model in headless Chromium (WebAssembly backend, no GPU),
// runs one request per model and records the page's own measurements.
// Run: node tests/browser/demo_live.mjs [out.json]   (CI: .github/workflows/demo-browser.yml)
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
import os from "node:os";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const out = process.argv[2] || "demo_live_results.json";
const only = process.env.DEMO_MODELS ? process.env.DEMO_MODELS.split(",") : null;
const port = 8900;
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 800));

const PROMPTS = {
  chat: "Give me three name ideas for a bakery.",
  reasoning: "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?",
  code: "Write a Python function that checks whether a string is a palindrome.",
  summarize: "Summarize: The city council met on Tuesday to discuss the new budget. Members agreed to increase funding for public parks and libraries, while cutting spending on road expansion. The mayor said the changes reflect residents' priorities gathered in a survey last spring. A final vote is planned for next month.",
  similarity: "Compare these sentences:\nThe cat sat on the mat.\nA cat was sitting on a rug.\nStock prices fell sharply today.",
};
const MEDIA = {
  transcribe: ["https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/jfk.wav", "audio/wav", "#audio"],
  "classify-image": ["https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/tiger.jpg", "image/jpeg", "#image"],
};

const results = [];
const browser = await chromium.launch();
try {
  // Hugging Face rejects some requests from the default headless user agent (HTTP 405).
  const ctx = await browser.newContext({ userAgent: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => console.log("pageerror:", e.message));
  page.on("console", (m) => m.type() === "error" && console.log("console:", m.text()));
  await page.goto(`http://localhost:${port}/demo/`);
  await page.waitForFunction(() => window.__demo?.libVersion, null, { timeout: 120000 });
  console.log("crossOriginIsolated:", await page.evaluate(() => window.crossOriginIsolated));
  await page.waitForFunction(() => Object.keys(window.__demo.sizes).length === window.__demo.catalog.length, null, { timeout: 60000 });
  const catalog = await page.evaluate(() => window.__demo.catalog);
  const sizes = await page.evaluate(() => window.__demo.sizes);
  for (const m of catalog) {
    if (only && !only.includes(m.id)) continue;
    const rec = { model: m.id, route: m.route, size_mb: sizes[m.id]?.mb, size_source: sizes[m.id]?.source };
    if (m.requires_webgpu && !(await page.evaluate(() => window.__demo.hasWebGPU))) {
      rec.ok = true; rec.skipped = "needs WebGPU (headless runner has none)";
      console.log(JSON.stringify(rec)); results.push(rec); continue;
    }
    const t0 = Date.now();
    try {
      await page.selectOption("#route-mode", m.id);
      if (MEDIA[m.route]) {
        const [url, mime, sel] = MEDIA[m.route];
        const buf = Buffer.from(await (await fetch(url)).arrayBuffer());
        await page.setInputFiles(sel, { name: path.basename(url), mimeType: mime, buffer: buf });
        await page.fill("#prompt", "");
      } else await page.fill("#prompt", PROMPTS[m.route]);
      await page.evaluate(() => { window.__demo.lastMeasurement = null; });
      await page.click("#run");
      await page.waitForFunction(() => !document.getElementById("run").disabled && document.getElementById("run-stats").textContent || document.querySelector("#output .error"), null, { timeout: 600000 });
      const err = await page.$eval("#output", (e) => e.querySelector(".error")?.textContent || null);
      if (err) throw new Error(err);
      rec.output = (await page.textContent("#output")).trim().slice(0, 400);
      rec.measurement = await page.evaluate(() => window.__demo.lastMeasurement);
      rec.ok = true;
      // Unload so every model gets a cold load and memory stays bounded.
      await page.evaluate((id) => document.querySelector(`[data-unload="${id}"]`)?.click(), m.id);
      await page.waitForFunction((id) => !window.__demo.loaded.has(id), m.id);
    } catch (e) {
      rec.ok = false; rec.error = String(e.message || e).slice(0, 500);
    }
    rec.wall_s = (Date.now() - t0) / 1000;
    console.log(JSON.stringify(rec));
    results.push(rec);
  }
  await page.screenshot({ path: out.replace(/\.json$/, ".png"), fullPage: true });
} finally {
  await browser.close();
  srv.kill();
}
const meta = { date: new Date().toISOString(), runner: process.env.RUNNER_NAME || os.hostname(), cpus: os.cpus().length, cpu_model: os.cpus()[0]?.model, mem_gb: +(os.totalmem() / 2 ** 30).toFixed(1), browser: "chromium (playwright, headless)" };
writeFileSync(out, JSON.stringify({ meta, results }, null, 2));
console.log("DEMO_LIVE_BEGIN\n" + JSON.stringify({ meta, results }) + "\nDEMO_LIVE_END");
const failed = results.filter((r) => !r.ok);
console.log(`${results.length - failed.length}/${results.length} models ran`);
if (failed.length) process.exitCode = 1;
