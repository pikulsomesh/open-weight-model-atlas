// Offline test for site/bigger.html (24 and 32 GB machines) and site/tasks.html (extra tasks).
// Run: node tests/browser/extra_offline.test.mjs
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
  const codes = () => page.$$eval("#results tbody .lic-code", (e) => e.map((x) => x.textContent.trim()));
  const total = async () => +(await page.textContent("#results")).match(/All (\d+) model/)[1];

  await page.goto(`http://localhost:${port}/bigger.html`);
  await page.waitForSelector("table.x-list tbody tr");
  if ((await page.$$("ol.picks > li")).length !== 3) fail("bigger: three top picks expected");
  const n32 = await total();
  await page.selectOption("#tier", "pc_24g");
  const n24 = await total();
  if (n24 > n32) fail(`24 GB should not fit more models than 32 GB (${n24} vs ${n32})`);
  await page.check("#need");
  if ((await total()) >= n24) fail("hiding models that fit 16 GB should shorten the list");
  if (!/hw=pc_24g.*need=1/.test(page.url())) fail("bigger: address should carry the choices");
  await page.selectOption("#lic", "permissive");
  if ((await codes()).some((l) => l !== "A")) fail("bigger: license filter");
  if (!/Scored at full size, loss not measured/.test(await page.textContent("#results"))) fail("bigger: missing score status");

  await page.goto(`http://localhost:${port}/tasks.html`);
  await page.waitForSelector(".x-task");
  const tasks = await page.$$eval("#task option", (o) => o.map((x) => x.value));
  if (tasks.length < 3) fail("tasks: too few tasks: " + tasks.join(","));
  for (const t of tasks) {
    await page.selectOption("#task", t);
    if ((await page.$$("ol.picks > li")).length !== 3) fail(`tasks: three picks expected for ${t}`);
    const src = await page.$$(".x-task > p a");
    if (src.length !== (await page.$$(".x-task")).length) fail(`tasks: every table needs a source link (${t})`);
  }
  await page.selectOption("#lic", "commercial_ab");
  if ((await codes()).some((l) => !["A", "B"].includes(l))) fail("tasks: license filter");
  await page.setViewportSize({ width: 375, height: 800 });
  for (const u of ["bigger.html", "tasks.html"]) {
    await page.goto(`http://localhost:${port}/${u}`);
    await page.waitForSelector("#results h2");
    const sw = await page.evaluate(() => document.documentElement.scrollWidth);
    if (sw > 375) fail(`${u}: horizontal scroll at phone width: ${sw}`);
  }
  await page.goto(`http://localhost:${port}/index.html`);
  for (const u of ["bigger.html", "tasks.html"]) if (!(await page.$(`a[href="${u}"]`))) fail("home page should link to " + u);
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "extra pages offline test FAILED" : "extra pages offline test passed");
} finally { await browser.close(); srv.kill(); }
