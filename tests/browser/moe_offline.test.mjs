// Offline test for the bigger mixture-of-experts box (site/moe.js), on made-up sizes and speeds.
// Run: node tests/browser/moe_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 9265 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const near = (a, b) => Math.abs(a - b) < 1e-6;
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.route(/\/data\/atlas(\.json|\/index\.json)$/, (r) => r.fulfill({ status: 404, body: "" }));
  const sample = await (async () => { const { readFileSync } = await import("node:fs"); return JSON.parse(readFileSync(path.join(root, "site/data/sample_atlas.json"))); })();
  // One large text model of the sample becomes a mixture-of-experts model with a known file.
  const big = sample.records.filter((r) => r.sub_area === "text.chat" && r.quant_method === "none").sort((a, b) => b.params_total - a.params_total)[0];
  Object.assign(big, { role: "reference", license_tier: "A", disk_gb: 60, min_mem_gb: 61, context_length: 131072 });
  big.norm_score = { "text.chat": { value: 88, evidence_level: "PUBLISHED" } };
  await page.route(/sample_atlas\.json$/, (r) => r.fulfill({ json: sample }));
  const rule = { fits_fraction: 0.9, ram_options: [16, 32, 64], ram_reserved_gb: 4, min_cached_share: 0.5, gpu_speed: null, disk_speed: null };
  const moe = { rule, models: { [big.model_id]: { file_gb: 20, expert_gb: 18, active_share: 0.0625 } } };
  await page.route(/data\/moe\.json$/, (r) => r.fulfill({ json: moe }));
  const open = async (hash) => { await page.goto("about:blank"); await page.goto(`http://localhost:${port}/#task=text.chat&${hash}`); await page.waitForSelector("#shortlist h2, #shortlist p"); await page.waitForTimeout(300); };
  const text = async () => (await page.$(".moe-off")) ? page.textContent(".moe-off") : "";

  // ---- the rule itself ----
  await open("hw=gpu_8g");
  const f = (args) => page.evaluate((a) => window.ATLAS_MOE.fit(...a), args);
  const m = { file_gb: 20, expert_gb: 18, active_share: 0.0625 };
  const gpu = { class: "gpu", usable_mem_gb: 10 }, cpu = { class: "cpu", usable_mem_gb: 14 };
  const g = await f([m, gpu, 32, 1, rule]);
  if (!g || g.mode !== "gpu" || !near(g.moved_gb, 12) || g.speed !== null) fail("gpu mode: 9 - 2 - 1 = 6 GB of experts stay on the card, 12 move: " + JSON.stringify(g));
  if (await f([m, gpu, 16, 1, rule])) fail("12 GB of experts must not fit 16 GB of main memory (10.8 GB after reserve and headroom)");
  if (await f([m, { class: "gpu", usable_mem_gb: 24 }, 32, 1, rule])) fail("a model that fits whole must not be listed");
  if (await f([m, { class: "gpu", usable_mem_gb: 3 }, 64, 1, rule])) fail("the always-used part must fit on the card");
  const d = await f([m, cpu, 32, 1, rule]);
  if (!d || d.mode !== "disk" || !near(d.moved_gb, 8.4)) fail("disk mode: 12.6 - 3 = 9.6 GB of experts cached: " + JSON.stringify(d));
  if (await f([m, { class: "cpu", usable_mem_gb: 12 }, 32, 1, rule])) fail("under half of the experts in memory must not be listed");
  if (await f([m, { class: "mobile", usable_mem_gb: 14 }, 32, 1, rule])) fail("phones are not covered");
  const t = await f([{ ...m, file_gb: 35, lookup_gb: 15 }, gpu, 32, 1, rule]);
  if (!t || !near(t.moved_gb, 12)) fail("a lookup table read from the SSD must not count as memory: " + JSON.stringify(t));
  const sp = await f([m, cpu, 32, 1, { ...rule, disk_speed: { ram_gb_s: [10, 20], ssd_gb_s: [1, 2], miss_factor: [1, 0.5] } }]);
  if (!near(sp.speed[0], 1 / (3.125 / 10 + 0.525)) || !near(sp.speed[1], 1 / (3.125 / 20 + 0.525 * 0.5 / 2))) fail("disk speed range: " + JSON.stringify(sp.speed));

  // ---- the box ----
  if (!/partly outside the graphics card: 1/.test(await text())) fail("gpu box should list the model: " + await text());
  if (!/speed not estimated yet/.test(await text())) fail("no speed inputs: the box must say so");
  if (!/PREDICTED/.test(await text()) || !/does not count this as a fit/.test(await text())) fail("the box must be marked PREDICTED and apart from the fit counts");
  if ((await page.textContent("#shortlist")).includes(big.model_id.split("/").pop())) fail("the model must not be among the top picks");
  const count = await page.textContent("#count");
  await page.click(".moe-off summary");
  await page.selectOption(".moe-ram select", "16");
  await page.waitForTimeout(300);
  if (!/None with this much main memory/.test(await text())) fail("16 GB: say that none fits");
  if (!page.url().includes("ram=16")) fail("the memory choice should be in the link");
  if (!(await page.$eval(".moe-off", (e) => e.open))) fail("the box should stay open after a choice");
  if (await page.evaluate(() => document.activeElement?.closest(".moe-ram") == null)) fail("focus should stay on the memory choice");
  if (await page.textContent("#count") !== count) fail("the memory choice must not change the fit count");
  await open("hw=all"); if (await text()) fail("no box without a device");
  await open("hw=phone_8g"); if (await text()) fail("no box for phones");
  moe.models = {}; await open("hw=gpu_8g"); if (await text()) fail("no box without listed models");
  await page.unroute(/data\/moe\.json$/);
  await page.route(/data\/moe\.json$/, (r) => r.fulfill({ status: 404, body: "" }));
  await open("hw=gpu_8g"); if (await text()) fail("no box without the data file");
  if (errors.length) fail("page errors: " + errors.join(" | "));
  if (!process.exitCode) console.log("moe offline test passed");
} finally { await browser.close(); srv.kill(); }
