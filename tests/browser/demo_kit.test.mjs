// Try it live driving the local kit: starts the hot-swap engine with mock workers and the
// 16 GB kit profile, opens /demo/#backend=kit from it, and runs a two-step turn.
// Skips when router/hotswap is not in the checkout. Run: node tests/browser/demo_kit.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
if (!existsSync(path.join(root, "router/hotswap/server.py"))) { console.log("demo kit test skipped: router/hotswap not present"); process.exit(0); }
const port = 8780 + Math.floor(Math.random() * 20);
const srv = spawn("python3", ["-m", "router.hotswap.server", "--mock", "--port", String(port), "--budget-gb", "16",
  "--profile", "kit/profiles/edge-16gb.yaml", "--static", "site", "--sessions", "/tmp/atlas-kit-test-sessions"], { cwd: root, stdio: "inherit" });
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  for (let i = 0; i < 40; i++) { try { await fetch(`http://127.0.0.1:${port}/atlas/status`); break; } catch { await new Promise((r) => setTimeout(r, 250)); } }
  const page = await browser.newPage({ viewport: { width: 1280, height: 1000 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  await page.route(/huggingface\.co|jsdelivr/, (r) => r.abort()); // the kit page needs neither
  await page.goto(`http://127.0.0.1:${port}/demo/#backend=kit`);
  await page.waitForFunction(() => window.__demo?.state.backend === "kit", null, { timeout: 15000 });
  await page.waitForFunction(() => /Connected/.test(document.getElementById("kit-status").textContent), null, { timeout: 10000 }).catch(async () => fail("kit status: " + (await page.textContent("#kit-status"))));
  await page.fill("#prompt", "Write a python function to add two numbers, then summarize it");
  await page.click("#run");
  await page.waitForFunction(() => !window.__demo.state.busy, null, { timeout: 60000 });
  const cards = await page.$$eval("#thread .msg.bot", (e) => e.map((x) => x.querySelector(".who")?.textContent || ""));
  if (cards.length !== 2 || !/code/i.test(cards[0]) || !/Summariz/i.test(cards[1])) fail("expected code then summarize: " + JSON.stringify(cards));
  await page.waitForFunction(() => /GB of/.test(document.getElementById("budget-text").textContent), null, { timeout: 10000 });
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "demo kit test FAILED" : "demo kit test passed");
} finally { await browser.close(); srv.kill(); }
