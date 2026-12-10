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
  speak: "Read this aloud: Small open models can run on your own computer.",
  "make-image": "Draw a watercolor painting of a lighthouse at sunset.",
};
const MEDIA = {
  transcribe: ["https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/jfk.wav", "audio/wav", "#audio"],
  "classify-image": ["https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/tiger.jpg", "image/jpeg", "#image"],
  "describe-image": ["https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/tiger.jpg", "image/jpeg", "#image"],
};
const MEDIA_PROMPT = { "classify-image": "Classify this image.", "describe-image": "Describe this image.", transcribe: "" };

// Send the composer and wait for the turn to finish; returns the last card's text or error.
async function sendAndRead(page) {
  await page.click("#run");
  await page.waitForFunction(() => !window.__demo.state.busy && !document.getElementById("run").disabled, null, { timeout: 900000 });
  return page.evaluate(() => {
    const last = [...document.querySelectorAll("#thread .msg.bot")].at(-1);
    return { text: (last?.querySelector(".out")?.textContent || "").trim(), error: last?.querySelector(".error")?.textContent || null };
  });
}

const results = [];
const browser = await chromium.launch();
try {
  // Hugging Face rejects some requests from the default headless user agent (HTTP 405).
  const ctx = await browser.newContext({ userAgent: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => console.log("pageerror:", e.message));
  page.on("console", (m) => m.type() === "error" && console.log("console:", m.text()));
  await page.goto(`http://localhost:${port}/demo/`);
  // Only the router loads at page open.
  await page.waitForFunction(() => window.__demo?.routerReady, null, { timeout: 180000 });
  const atOpen = await page.evaluate(() => [...window.__demo.loaded.keys()]);
  console.log("loaded at page open:", JSON.stringify(atOpen));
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
        await page.fill("#prompt", MEDIA_PROMPT[m.route] ?? "");
      } else await page.fill("#prompt", PROMPTS[m.route]);
      await page.evaluate(() => { window.__demo.lastMeasurement = null; });
      const out = await sendAndRead(page);
      if (out.error) throw new Error(out.error);
      rec.output = out.text.slice(0, 400);
      rec.measurement = await page.evaluate(() => window.__demo.lastMeasurement);
      rec.ok = true;
      // Unload so every model gets a cold load and memory stays bounded (the router stays).
      await page.evaluate((id) => window.__demo.engine.unload(id), m.id);
    } catch (e) {
      rec.ok = false; rec.error = String(e.message || e).slice(0, 500);
    }
    rec.wall_s = (Date.now() - t0) / 1000;
    console.log(JSON.stringify(rec));
    results.push(rec);
  }
  // Multi-model chain on real models: photo -> description -> speech, with session handoff.
  if (!only) {
    const rec = { model: "chain:describe-image+speak", route: "chain" };
    const t0 = Date.now();
    try {
      await page.selectOption("#route-mode", "auto");
      const buf = Buffer.from(await (await fetch(MEDIA["describe-image"][0])).arrayBuffer());
      await page.setInputFiles("#image", { name: "tiger.jpg", mimeType: "image/jpeg", buffer: buf });
      await page.fill("#prompt", "Describe this photo, then read the description aloud.");
      const n = await page.$$eval("#thread .msg.bot", (e) => e.length);
      const o = await sendAndRead(page);
      if (o.error) throw new Error(o.error);
      rec.steps = await page.$$eval("#thread .msg.bot", (els, n) => els.slice(n).map((e) => ({ who: e.querySelector(".who")?.textContent, swap: e.querySelector(".swap")?.textContent, stats: e.querySelector(".stats")?.textContent })), n);
      rec.has_audio = !!(await page.$("#thread .msg.bot:last-child audio"));
      rec.ok = rec.steps.length === 2 && rec.has_audio;
      if (!rec.ok) rec.error = "expected two steps ending in audio";
    } catch (e) { rec.ok = false; rec.error = String(e.message || e).slice(0, 500); }
    rec.wall_s = (Date.now() - t0) / 1000;
    rec.swap_log = await page.evaluate(() => window.__demo.engine.log.slice(-8));
    console.log(JSON.stringify(rec)); results.push(rec);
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
