// Accessibility checks: axe-core rules (WCAG 2.2 A and AA) on every page in light and dark, plus the
// keyboard path on the home page. Runs on the fictitious sample, split the way the pages build does it,
// so it also covers the small per-task files (site/lite.js) and the per-model files (site/modeldata.js).
// Run: node tests/browser/a11y.test.mjs   (needs playwright and axe-core)
import { createRequire } from "node:module";
import { spawn, execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { cpSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import os from "node:os";
import path from "node:path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const axe = readFileSync(process.env.AXE_PATH || require.resolve("axe-core/axe.min.js"), "utf8");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const tmp = mkdtempSync(path.join(os.tmpdir(), "atlas-a11y-"));
const site = path.join(tmp, "site");
cpSync(path.join(root, "site"), site, { recursive: true, filter: (p) => !p.startsWith(path.join(root, "site/data/atlas")) && !p.startsWith(path.join(root, "site/data/models")) });
execFileSync("python3", [path.join(root, "tools/split_atlas.py"), path.join(site, "data/sample_atlas.json"), path.join(site, "data/atlas")]);
execFileSync("python3", [path.join(root, "tools/build_lite.py"), path.join(site, "data/atlas")]);
execFileSync("python3", [path.join(root, "tools/build_downloads.py"), path.join(root, "site/data/atlas.json"), path.join(site, "data/v1")]);
const port = 9065 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", site], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const base = `http://localhost:${port}/`;
let failed = 0;
const fail = (m) => { console.error("FAIL:", m); failed++; };
const browser = await chromium.launch();

async function audit(page, name) {
  await page.evaluate(axe);
  const found = await page.evaluate(async () => (await window.axe.run(document, {
    resultTypes: ["violations"], runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"],
  })).violations.map((v) => ({ id: v.id, n: v.nodes.length, at: v.nodes[0].target.join(" "), why: v.nodes[0].failureSummary })));
  for (const v of found) fail(`${name}: ${v.id} (${v.n}) at ${v.at}\n  ${v.why}`);
}

try {
  const ids = [...new Set(JSON.parse(readFileSync(path.join(site, "data/sample_atlas.json"), "utf8")).records.map((r) => r.model_id))];
  const pages = ["index.html", "index.html#hw=all", "about.html", "measured.html", "findings.html", "guide.html", "kit.html", "demo/index.html",
    "whats-new.html", "downloads.html", "bigger.html", "tasks.html", "speeds.html", `model.html?id=${ids[0]}`, `compare.html#m=${ids[0]},${ids[1]}`];
  await Promise.all(["light", "dark"].map(async (theme) => {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    await ctx.addInitScript((t) => localStorage.setItem("atlas-theme", t), theme);
    for (const p of pages) {
      const page = await ctx.newPage();
      await page.goto(base + p);
      if (p.startsWith("index")) await page.waitForSelector("#matrix tbody tr", { state: "attached" });
      else await page.waitForTimeout(400);
      await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
      await page.waitForTimeout(300);
      await audit(page, `${p} ${theme}`);
      await page.close();
    }
    await ctx.close();
  }));

  // Keyboard only: skip link, table as one Tab stop with arrow keys, details open, close, focus returns.
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const full = [];
  page.on("request", (r) => { if (/\/data\/atlas\/[a-z0-9_]+__[a-z0-9_]+\.json$/.test(r.url())) full.push(r.url()); });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(base + "index.html#hw=all");
  await page.waitForSelector("#matrix button.cell");
  await page.keyboard.press("Tab");
  if (!(await page.evaluate(() => document.activeElement.matches(".skip-link")))) fail("first Tab stop should be the skip link");
  await page.keyboard.press("Enter");
  if (!(await page.evaluate(() => document.activeElement.matches("main")))) fail("skip link should move focus to the content");
  if (!page.url().includes("hw=all")) fail("skip link must not drop the filters from the address");
  if ((await page.$$eval("#matrix button.cell", (b) => b.filter((x) => x.tabIndex === 0).length)) !== 1) fail("the table should be a single Tab stop");
  await page.focus('#matrix button.cell[tabindex="0"]');
  const at = () => page.evaluate(() => { const td = document.activeElement.closest("td"); return td ? [td.parentElement.rowIndex, td.cellIndex].join() : ""; });
  const from = await at();
  await page.keyboard.press("ArrowDown");
  if (!(await at()) || (await at()) === from) await page.keyboard.press("ArrowRight");
  const to = await at();
  if (!to || to === from) fail(`arrow keys should move between cells (${from} -> ${to})`);
  await page.keyboard.press("Enter");
  await page.waitForSelector("#detail .grid");
  if (!(await page.evaluate(() => document.activeElement.id === "detail-title"))) fail("opening details should move focus to their heading");
  await audit(page, "details panel");
  await page.keyboard.press("Escape");
  if (await page.isVisible("#detail")) fail("Escape should close the details");
  if ((await at()) !== to) fail("closing details should return focus to the cell");
  // Screen readers hear one short status after a filter change.
  const before = await page.textContent("#status");
  await page.click('#areas button[data-area="speech"]');
  await page.waitForFunction((t) => document.getElementById("status").textContent !== t, before);
  if (!/model/.test(await page.textContent("#status"))) fail("status should give the number of models");
  if (full.length) fail("home page should not download full task files: " + full.join(", "));
  // A failed download says so and offers another try.
  await page.route(/\/lite\/text__chat\.json$/, (r) => r.abort());
  await page.goto(base + "about.html");
  await page.goto(base + "index.html#task=text.chat");
  await page.waitForSelector("[data-retry]");
  await page.unroute(/\/lite\/text__chat\.json$/);
  await page.click("[data-retry]");
  await page.waitForSelector("#shortlist .pick, #shortlist .empty");
  if (errors.length) fail("page errors: " + errors.join(" | "));
} finally {
  await browser.close();
  srv.kill();
  rmSync(tmp, { recursive: true, force: true });
}
console.log(failed ? `${failed} accessibility problem(s)` : "accessibility checks passed");
process.exit(failed ? 1 : 0);
