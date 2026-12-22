// Phone and tablet checks for every page: no sideways page scroll, controls big enough to tap,
// filters and model details as sheets (Back, Escape and the buttons close them).
// Run: node tests/browser/mobile_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 8965 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const base = `http://localhost:${port}/`;
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();

async function open(url, width, height = 800) {
  const ctx = await browser.newContext({ viewport: { width, height }, isMobile: true, hasTouch: true, serviceWorkers: "block" });
  const page = await ctx.newPage();
  page.errors = [];
  page.on("pageerror", (e) => { if (!/dynamically imported module/.test(e.message)) page.errors.push(e.message); });
  // The fictitious sample keeps the atlas page independent of the snapshot; nothing leaves the machine.
  await page.route(/\/data\/(atlas(\.json|\/)|models\/|links\/)/, (r) => r.fulfill({ status: 404, body: "" }));
  await page.route((u) => u.hostname !== "localhost", (r) => r.abort());
  await page.goto(base + url);
  return page;
}
const READY = { "index.html#hw=all": "#matrix thead th", "guide.html": "#g-devices td", "kit.html#tier=cpu_4c_16g&lic=any": "table.kit td", "findings.html": ".cu-chart svg", "about.html": "#coverage svg", "measured.html": "h1", "compare.html#m=example-org/chat-1b,example-org/chat-3b,example-org/chat-8b": "#cmp-table td", "model.html": "h1", "demo/": "#examples .chip", "whats-new.html": "details.week", "downloads.html": "h1", "bigger.html": "table.x-list td", "tasks.html": ".x-task td", "speeds.html": "#cmd" };

try {
  await Promise.all(Object.entries(READY).map(async ([url, sel]) => {
    for (const w of [320, 390, 768]) {
      const p = await open(url, w);
      await p.waitForSelector(sel, { state: "attached" });
      await p.evaluate(() => {
        document.querySelectorAll("details").forEach((d) => (d.open = true));
        document.querySelectorAll(".doc-main > section").forEach((s) => s.classList.add("on"));
      });
      await p.waitForTimeout(300);
      const r = await p.evaluate(() => ({
        sw: document.documentElement.scrollWidth,
        small: [...document.querySelectorAll("button, select, input[type=search], header.top a")]
          .map((e) => [e, e.getBoundingClientRect()]).filter(([e, b]) => b.width && b.height && b.height < 36 && !e.closest(".pin"))
          .map(([e, b]) => `${e.tagName}#${e.id}.${e.className} ${Math.round(b.height)}px`),
      }));
      if (r.sw > w) fail(`${url} scrolls sideways at ${w}px: ${r.sw}`);
      if (r.small.length) fail(`${url} at ${w}px has small tap targets: ${[...new Set(r.small)].slice(0, 5).join("; ")}`);
      if (p.errors.length) fail(`${url} at ${w}px: ${p.errors.join(" | ")}`);
      await p.context().close();
    }
  }));

  // Filters sheet.
  const p = await open("index.html#hw=all", 390);
  await p.waitForSelector("#matrix thead th", { state: "attached" });
  const locked = () => p.evaluate(() => document.documentElement.classList.contains("sheet-open"));
  const task = () => p.$eval('#areas input[name="task"]:checked', (i) => i.value);
  const other = async (not) => p.$eval(`#areas button[data-area]:not([data-area="${not.split(".")[0]}"])`, (b) => b.dataset.area);
  const t0 = await task();
  await p.click("#filters-toggle");
  await p.waitForSelector("#filters.sheet");
  if (!(await locked())) fail("the page behind the filters should not scroll");
  if (!(await p.$eval("main", (m) => m.inert))) fail("the page behind the filters should be inert");
  await p.click(`#areas button[data-area="${await other(t0)}"]`);
  const t1 = await task();
  if (t1 === t0) fail("choosing an area in the sheet should change the task");
  if (!/Show \d+ models?|No models match/.test(await p.textContent('[data-sheet-close="results"]'))) fail("sheet button should give the result count");
  await p.click('[data-sheet-close="results"]');
  await p.waitForFunction(() => !document.querySelector("#filters.sheet") && !history.state?.sheet);
  await p.waitForTimeout(300);
  if ((await task()) !== t1 || !p.url().includes("task=" + t1)) fail("closing the filters must keep the choices");
  if (await locked()) fail("closing the filters should unlock the page");
  // Phone Back button closes the sheet, keeps the choices and stays on the page.
  await p.click("#filters-toggle");
  await p.waitForSelector("#filters.sheet");
  await p.click(`#areas button[data-area="${await other(t1)}"]`);
  const t2 = await task();
  await p.evaluate(() => history.back());
  await p.waitForFunction(() => !document.querySelector("#filters.sheet"));
  await p.waitForTimeout(300);
  if ((await task()) !== t2 || !p.url().includes("task=" + t2)) fail("Back should close the filters and keep the choices");
  // Escape.
  await p.click("#filters-toggle");
  await p.waitForSelector("#filters.sheet");
  await p.keyboard.press("Escape");
  await p.waitForFunction(() => !document.querySelector("#filters.sheet") && !history.state?.sheet);
  if ((await p.evaluate(() => document.activeElement.id)) !== "filters-toggle") fail("focus should return to the filters button");
  // Details sheet: opens over the page and returns to the same place.
  await p.goto(base + "index.html#task=" + t0 + "&hw=all"); await p.reload();
  await p.waitForSelector("#matrix td[data-cell]");
  await p.$eval("#matrix td[data-cell]", (e) => e.scrollIntoView({ block: "center" }));
  const y0 = await p.evaluate(() => scrollY);
  await p.click("#matrix td[data-cell]");
  await p.waitForSelector("#detail.sheet");
  await p.click("#detail .close");
  await p.waitForFunction(() => !document.querySelector("#detail.sheet") && !history.state?.sheet);
  await p.waitForTimeout(300);
  if (Math.abs((await p.evaluate(() => scrollY)) - y0) > 4) fail("closing the details should return to the same place");
  await p.click("#matrix td[data-cell]");
  await p.waitForSelector("#detail.sheet");
  await p.evaluate(() => history.back());
  await p.waitForFunction(() => document.querySelector("#detail").hidden);
  if (await locked()) fail("Back should unlock the page");
  if (p.errors.length) fail("page errors: " + p.errors.join(" | "));

  // Desktop: no sheet parts, details stay in the page.
  const d = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await d.route(/\/data\/(atlas(\.json|\/)|models\/|links\/)/, (r) => r.fulfill({ status: 404, body: "" }));
  await d.goto(base + "index.html#hw=all");
  await d.waitForSelector("#matrix td[data-cell]");
  if ((await d.isVisible(".sheet-head")) || (await d.isVisible(".sheet-foot"))) fail("sheet title and button should not show on desktop");
  await d.click("#matrix td[data-cell]");
  await d.waitForSelector("#detail:not([hidden])");
  if (await d.$("#detail.sheet")) fail("details should not open as a sheet on desktop");
} finally {
  await browser.close();
  srv.kill();
}
if (!process.exitCode) console.log("mobile offline: ok");
