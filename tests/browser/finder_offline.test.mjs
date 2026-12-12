// Offline test for the home-page quick finder (site/finder.js). Run: node tests/browser/finder_offline.test.mjs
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
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(`http://localhost:${port}/index.html`);
  await page.waitForSelector("#qf-out .pick", { timeout: 60000 });
  const fit = await page.evaluate(async () => (await (await fetch("data/meta.json")).json()).edge?.fit_tiers?.[0]);
  if (fit && (await page.inputValue("#qf-tier")) !== fit) fail("default device should be the edge fit tier " + fit);
  const n = await page.$$eval("#qf-out .pick", (e) => e.length);
  if (n < 1 || n > 3) fail("expected 1-3 picks, got " + n);
  const lic = await page.$$eval("#qf-out .lic-code", (e) => e.map((x) => x.textContent));
  if (lic.some((l) => !["A", "B"].includes(l))) fail("commercial default shows tier " + lic.join(","));
  const scores = await page.$$eval("#qf-out .pick-facts dd:first-of-type", (e) => e.map((x) => parseFloat(x.textContent)));
  if (scores.some((s, i) => i && s > scores[i - 1])) fail("picks should be ranked by score: " + scores.join(","));
  // Picks must match kits.json for the chosen device, task and license.
  await page.selectOption("#qf-tier", "sbc_4g"); await page.selectOption("#qf-task", "speech.asr"); await page.selectOption("#qf-lic", "any");
  const want = await page.evaluate(async () => ((await (await fetch("data/kits.json")).json()).kits["sbc_4g|any"].routes["speech.asr"] || []).map((p) => p.m.split("/").pop()));
  const got = await page.$$eval("#qf-out .pick-name", (e) => e.map((x) => x.textContent));
  if (JSON.stringify(want) !== JSON.stringify(got)) fail(`picks ${got} != kits.json ${want}`);
  // Compare link drives the atlas view below.
  await page.click("#qf-compare");
  await page.waitForTimeout(300);
  if (!/task=speech.asr/.test(page.url()) || !/hw=sbc_4g/.test(page.url())) fail("compare link should set the atlas task and device: " + page.url());
  if ((await page.inputValue("#sub-area")) !== "speech.asr") fail("atlas task select should follow the compare link");
  // Shared link #q=tier,task,lic preselects the finder.
  await page.goto("about:blank");
  await page.goto(`http://localhost:${port}/index.html#q=cpu_4c_8g,retrieval.embeddings,any`);
  await page.waitForSelector("#qf-out .pick, #qf-out .qf-empty");
  if ((await page.inputValue("#qf-task")) !== "retrieval.embeddings" || (await page.inputValue("#qf-tier")) !== "cpu_4c_8g") fail("#q= should preselect the finder");
  await page.setViewportSize({ width: 375, height: 800 });
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal scroll at phone width: " + sw);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "finder offline test FAILED" : "finder offline test passed");
} finally { await browser.close(); srv.kill(); }
