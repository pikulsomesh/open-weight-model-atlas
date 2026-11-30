// Offline UI test for site/demo: mocks transformers.js and the Hub API.
// Run: node tests/browser/demo_offline.test.mjs  (needs playwright + python3)
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 8765 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const mock = readFileSync(path.join(root, "tests/browser/mock_transformers.mjs"), "utf8");
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };

const browser = await chromium.launch();
try {
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.route("https://cdn.jsdelivr.net/**", (r) => r.fulfill({ contentType: "text/javascript", body: mock }));
  await page.route("https://huggingface.co/api/**", (r) => {
    const encdec = /distilbart|whisper/.test(r.request().url());
    const tree = encdec
      ? [{ path: "onnx/encoder_model_quantized.onnx", size: 10e6 }, { path: "onnx/decoder_model_merged_quantized.onnx", size: 30e6 }, { path: "onnx/decoder_model_quantized.onnx", size: 30e6 }, { path: "onnx/encoder_model.onnx", size: 99e6 }]
      : [{ path: "onnx/model_q4.onnx", size: 200e6 }, { path: "onnx/model_quantized.onnx", size: 25e6 }, { path: "onnx/model.onnx", size: 900e6 }];
    return r.fulfill({ contentType: "application/json", body: JSON.stringify(tree) });
  });
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  await page.goto(`http://localhost:${port}/demo/`);
  await page.waitForFunction(() => window.__demo?.libVersion === "mock");
  if (!(await page.evaluate(() => window.crossOriginIsolated))) fail("coi-sw.js should make the demo cross-origin isolated (multi-threaded WASM)");
  await page.waitForFunction(() => Object.keys(window.__demo.sizes).length === window.__demo.catalog.length);

  const cases = [
    ["Write a Python function to reverse a list", "code"],
    ["A bat and a ball cost $1.10. How much is the ball? Explain step by step.", "reasoning"],
    ["Give me three name ideas for a bakery.", "chat"],
    ["Summarize this: The meeting covered budget and hiring.", "summarize"],
    ["Compare these sentences:\nThe cat sat.\nA cat was sitting.\nStocks fell.", "similarity"],
  ];
  for (const [prompt, route] of cases) {
    await page.fill("#prompt", prompt);
    await page.click("#run");
    await page.waitForFunction(() => !document.getElementById("run").disabled && document.getElementById("run-stats").textContent.includes("MEASURED"), null, { timeout: 10000 });
    const body = await page.textContent("#decision-body");
    const want = (await page.evaluate((r) => window.__demo.routesInfo[r], route));
    if (!body.includes(want)) fail(`"${prompt.slice(0, 30)}" routed to: ${body}`);
  }
  const sizes = await page.evaluate(() => window.__demo.sizes);
  if (Math.round(sizes["Xenova/distilbart-cnn-6-6"].mb) !== 38) fail("encoder-decoder size should skip non-merged decoder: " + sizes["Xenova/distilbart-cnn-6-6"].mb);
  // Budget eviction: shrink the budget, models must be unloaded to fit.
  await page.evaluate(() => { const b = document.getElementById("budget"); b.value = 300; b.dispatchEvent(new Event("input")); b.dispatchEvent(new Event("change")); });
  await page.waitForFunction(() => [...window.__demo.loaded.values()].reduce((a, l) => a + l.bytes, 0) / 1048576 <= 300);
  await page.fill("#prompt", "Write a Python function to reverse a list");
  await page.click("#run");
  await page.waitForFunction(() => !document.getElementById("run").disabled);
  const usedMb = await page.evaluate(() => [...window.__demo.loaded.values()].reduce((a, l) => a + l.bytes, 0) / 1048576);
  if (usedMb > 300) fail("loaded models exceed budget: " + usedMb);
  // Embedding router path.
  await page.selectOption("#route-mode", "auto-emb");
  await page.fill("#prompt", "Write a short friendly email inviting my team to lunch on Friday.");
  await page.click("#run");
  await page.waitForFunction(() => !document.getElementById("run").disabled);
  const emb = await page.textContent("#decision-body");
  if (!emb.includes("embedding")) fail("embedding router not used: " + emb);
  // Unload button.
  const before = await page.evaluate(() => window.__demo.loaded.size);
  await page.click("[data-unload]");
  await page.waitForFunction((n) => window.__demo.loaded.size === n - 1, before);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  await page.screenshot({ path: process.env.SHOT || "/tmp/demo.png", fullPage: true });
  console.log(process.exitCode ? "demo offline test FAILED" : "demo offline test passed");
} finally {
  await browser.close();
  srv.kill();
}
