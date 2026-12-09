// Offline UI test for site/demo (Try it live): mocks transformers.js and the Hub API.
// Checks: only the router loads at page open; routing and multi-step plans; one model per
// group swaps; budget eviction; session memory handoff; prefetch; settings; phone width.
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
const PNG = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==", "base64");

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 1000 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => m.type() === "error" && !/Failed to load resource/.test(m.text()) && errors.push(m.text()));
  await page.route("https://cdn.jsdelivr.net/**", (r) => r.fulfill({ contentType: "text/javascript", body: mock }));
  let weightFetches = 0;
  await page.route("https://huggingface.co/**", (r) => {
    const url = r.request().url();
    if (url.includes("/api/models/")) {
      const encdec = /distilbart|whisper|speecht5/.test(url);
      const tree = encdec
        ? [{ path: "onnx/encoder_model_quantized.onnx", size: 10e6 }, { path: "onnx/decoder_model_merged_quantized.onnx", size: 30e6 }, { path: "onnx/decoder_model_quantized.onnx", size: 30e6 }, { path: "onnx/encoder_model.onnx", size: 99e6 }, { path: "onnx/decoder_model_merged.onnx", size: 99e6 }]
        : [{ path: "onnx/model_q4.onnx", size: 200e6 }, { path: "onnx/model_q4f16.onnx", size: 180e6 }, { path: "onnx/model_quantized.onnx", size: 25e6 }, { path: "onnx/model.onnx", size: 900e6 }];
      return r.fulfill({ contentType: "application/json", body: JSON.stringify(tree) });
    }
    weightFetches++;
    return r.fulfill({ contentType: "application/octet-stream", body: Buffer.alloc(16) });
  });
  // Fake a WebGPU adapter so WebGPU-only routes (image generation) are exercised.
  await page.addInitScript(() => { Object.defineProperty(navigator, "gpu", { value: { requestAdapter: async () => ({ info: { vendor: "mock" }, features: new Set(["shader-f16"]) }) } }); });
  await page.goto(`http://localhost:${port}/demo/`);
  await page.waitForFunction(() => window.__demo?.routerReady, null, { timeout: 15000 });
  if (!(await page.evaluate(() => window.crossOriginIsolated))) fail("coi-sw.js should make the demo cross-origin isolated (multi-threaded WASM)");

  // 1. At page open only the router is in memory.
  const atOpen = await page.evaluate(() => [...window.__demo.loaded.values()].map((r) => ({ id: r.model.id, pinned: r.pinned })));
  if (atOpen.length !== 1 || !atOpen[0].pinned || !/MiniLM/.test(atOpen[0].id)) fail("only the pinned router should be loaded at open: " + JSON.stringify(atOpen));
  await page.waitForFunction(() => Object.keys(window.__demo.sizes).length === window.__demo.catalog.length);

  const send = async (prompt) => {
    const n = await page.$$eval("#thread .msg.bot", (e) => e.length);
    await page.fill("#prompt", prompt);
    await page.click("#run");
    await page.waitForFunction(() => !document.getElementById("run").disabled && !window.__demo.state.busy, null, { timeout: 15000 });
    return page.$$eval("#thread .msg.bot", (els, n) => els.slice(n).map((e) => ({ who: e.querySelector(".who")?.textContent || "", out: e.querySelector(".out")?.textContent || e.textContent, swap: e.querySelector(".swap")?.textContent || "", saw: e.querySelector(".saw-body")?.textContent || "" })), n);
  };

  // 2. Single-route prompts.
  const cases = [
    ["Write a Python function to reverse a list", "Writing or explaining code"],
    ["Give me three name ideas for a bakery.", "General chat and writing"],
    ["Summarize this: The meeting covered budget and hiring. It ran long and ended with a vote.", "Summarizing a long text"],
    ["Compare these sentences:\nThe cat sat.\nA cat was sitting.\nStocks fell.", "Comparing sentences"],
  ];
  for (const [prompt, want] of cases) {
    const cards = await send(prompt);
    if (!cards.length || !cards[0].who.includes(want)) fail(`"${prompt.slice(0, 30)}" routed to: ${cards[0]?.who}`);
  }
  // Similarity reuses the router: nothing new loaded for it.
  const simCard = (await page.$$eval("#thread .msg.bot", (e) => e.at(-1).textContent));
  if (!/already in memory/.test(simCard)) fail("similarity should run on the resident router model: " + simCard.slice(0, 200));

  // 3. One model per group: code then chat swaps the text model.
  const textResident = await page.evaluate(() => [...window.__demo.loaded.values()].filter((r) => r.model.group === "text").map((r) => r.model.id));
  if (textResident.length > 1) fail("group policy should keep one text model in memory: " + textResident);

  // 4. Multi-step plan with a generated image (WebGPU is faked on) and session handoff.
  const chain = await send("Help me design a logo for a bakery called Biscuit and write a short image prompt for it, then draw it.");
  if (chain.length !== 2 || !/General chat/.test(chain[0].who) || !/Making an image/.test(chain[1].who)) fail("chain should plan chat then make-image: " + JSON.stringify(chain.map((c) => c.who)));
  if (!(await page.$("#thread img.gen"))) fail("generated image should be shown");
  const pins = await page.textContent("#pinned");
  if (!/Biscuit/.test(pins)) fail("named entity should be pinned automatically: " + pins);

  // 5. Follow-up uses session memory: the chat model sees earlier turns and the image card.
  const follow = await send("What name did we pick for the bakery?");
  if (!/Earlier in this conversation|answer from/.test(follow[0].saw) || !/Biscuit/.test(follow[0].saw)) fail("handoff packet should carry the session: " + follow[0].saw.slice(0, 300));

  // 6. Image attached: describe, then speak (vision then speech model).
  await page.setInputFiles("#image", { name: "photo.png", mimeType: "image/png", buffer: PNG });
  const vs = await send("Describe this photo, then read the description aloud.");
  if (vs.length !== 2 || !/Describing/.test(vs[0].who) || !/Text to speech/.test(vs[1].who)) fail("photo chain should be describe then speak: " + JSON.stringify(vs.map((c) => c.who)));
  if (!(await page.$("#thread audio"))) fail("speech output should have an audio player");

  // 7. Video is kit-only in the browser.
  const vid = await send("now create a video out of it");
  if (!/local kit/i.test(vid[0].out)) fail("video should explain the local kit: " + vid[0].out);

  // 8. Budget eviction keeps the router.
  await page.evaluate(() => { const b = document.getElementById("budget"); b.value = 256; b.dispatchEvent(new Event("input")); b.dispatchEvent(new Event("change")); });
  await page.waitForFunction(() => [...window.__demo.loaded.values()].filter((r) => !r.pinned).length === 0);
  if (!(await page.evaluate(() => [...window.__demo.loaded.values()].some((r) => r.pinned)))) fail("router must survive budget eviction");
  const log = await page.textContent("#swaplog");
  if (!/unload/.test(log) || !/load/.test(log)) fail("swap log should list loads and unloads: " + log.slice(0, 200));

  // 9. Settings: per-route choice is used.
  await page.click("#settings > summary");
  await page.selectOption('[data-choice="chat"]', "HuggingFaceTB/SmolLM2-360M-Instruct");
  const pick = await send("Give me three name ideas for a bakery.");
  if (!/SmolLM2/.test(pick[0].who)) fail("chosen chat model should be used: " + pick[0].who);
  // Manual model for one message from the composer.
  await page.selectOption("#route-mode", "Xenova/distilbart-cnn-6-6");
  const man = await send("Summarize: one two three four five six seven.");
  if (!/DistilBART/.test(man[0].who)) fail("composer model override should be used: " + man[0].who);
  await page.selectOption("#route-mode", "auto");

  // 10. Rules-only routing still works without the router model.
  await page.selectOption("#routing", "rules");
  const rules = await send("Write a Python function that sums a list");
  if (!/code/i.test(rules[0].who)) fail("rules routing: " + rules[0].who);

  // 11. Session export is valid atlas-session/0.1.
  const exported = await page.evaluate(() => window.__demo.session.toJSON());
  if (exported.schema !== "atlas-session/0.1" || !exported.turns.some((t) => t.plan?.length === 2)) fail("session export should carry plans");

  if (errors.length) fail("page errors: " + errors.join(" | "));
  await page.screenshot({ path: process.env.SHOT || "/tmp/demo.png", fullPage: true });
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  await page.screenshot({ path: (process.env.SHOT || "/tmp/demo.png").replace(/\.png$/, "_phone.png"), fullPage: true });
  console.log(`weight fetches (prefetch): ${weightFetches}`);
  console.log(process.exitCode ? "demo offline test FAILED" : "demo offline test passed");
} finally {
  await browser.close();
  srv.kill();
}
