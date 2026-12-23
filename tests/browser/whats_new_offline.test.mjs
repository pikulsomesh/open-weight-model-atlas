// Offline test for site/whats-new.html. Needs site/data/changes (tools/atlas_changes.py render --out site/data/changes).
// Run: node tests/browser/whats_new_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 9085 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const read = (f) => JSON.parse(readFileSync(path.join(root, f), "utf8"));
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = []; page.on("pageerror", (e) => errors.push(e.message));
  const idx = read("site/data/changes/index.json");
  await page.goto(`http://localhost:${port}/whats-new.html`);
  await page.waitForSelector("details.week");
  if ((await page.$$("details.week")).length !== idx.weeks.length) fail("one section per week");
  if ((await page.$$("details.week[open]")).length !== 1) fail("only the latest week starts open");
  if ((await page.isVisible("#follow")) !== idx.feed) fail("feed link should follow the feed");
  // Open a week with changes: its lists load on demand and hold every row.
  const w = idx.weeks.find((x) => x.counts.added > x.highlights.length);
  if (w) {
    const full = read(`site/data/changes/week-${w.start}.json`);
    const sel = `#week-${w.start}`;
    await page.evaluate((s) => (document.querySelector(s).open = true), sel);
    await page.waitForSelector(`${sel} [data-full=models] details`);
    await page.click(`${sel} [data-full=models] details:first-child > summary`);
    await page.waitForSelector(`${sel} [data-full=models] details:first-child tbody tr`);
    const rows = await page.$$eval(`${sel} [data-full=models] details:first-child tbody tr`, (r) => r.length);
    if (rows !== full.added.length) fail(`${rows} rows for ${full.added.length} new models`);
  }
  // Best picks: one row per task, every device on demand.
  const p = idx.weeks.find((x) => x.picks.length);
  if (p) {
    await page.evaluate((s) => (document.querySelector(s).open = true), `#week-${p.start}`);
    const n = await page.$$eval(`#week-${p.start} > table:first-of-type tbody tr`, (r) => r.length);
    const tasks = new Set(p.picks.map((x) => x.task)).size;
    if (n !== tasks) fail(`${n} best pick rows for ${tasks} tasks`);
  }
  await page.setViewportSize({ width: 375, height: 800 });
  await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  if (over > 0) fail(`page scrolls sideways by ${over}px at 375px`);

  // The ledger's best picks must match what Find a model shows (same order, unscored models aside).
  const picks = read("data/changes/state.json").picks;
  const atlas = await browser.newPage();
  atlas.on("pageerror", (e) => errors.push(e.message));
  let checked = 0;
  for (const [task, dev] of [["text.chat", "cpu_4c_16g"], ["vision.vqa", "phone_8g"], ["speech.asr", "gpu_16g"], ["retrieval.embeddings", "apple_8g"]]) {
    const want = picks[task]?.[dev]; if (!want) continue;
    await atlas.goto("about:blank");
    await atlas.goto(`http://localhost:${port}/index.html#task=${task}&hw=${dev}`);
    await atlas.waitForSelector("#shortlist .pick-name", { timeout: 60000 });
    const got = await atlas.$$eval("#shortlist .pick-name", (a) => a.map((x) => decodeURIComponent(x.getAttribute("href")).replace(/^(https:\/\/huggingface\.co\/|model\.html\?id=)/, "").replace(/&.*/, "")));
    if (got.slice(0, want.length).join() !== want.map((p) => p[0]).join()) fail(`${task} on ${dev}: site shows ${got}, ledger has ${want.map((p) => p[0])}`);
    checked++;
  }
  if (!checked) fail("no pick compared");
  if (errors.length) fail("page errors: " + errors.join(" | "));
  if (!process.exitCode) console.log(`ok: ${idx.weeks.length} weeks, ${checked} pick lists match the site`);
} finally { await browser.close(); srv.kill(); }
