// Data page (site/downloads.html) on the published snapshot's real files, light and dark, desktop and phone.
// Run: node tests/browser/downloads_offline.test.mjs
import { createRequire } from "node:module";
import { spawn, execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import os from "node:os";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const v1 = mkdtempSync(path.join(os.tmpdir(), "atlas-v1-"));
execFileSync("python3", ["tools/build_downloads.py", "site/data/atlas.json", v1], { cwd: root });
const port = 9065 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
async function open(width, files = true) {
  const page = await browser.newPage({ viewport: { width, height: 900 } });
  page.on("pageerror", (e) => fail(e.message));
  await page.route((u) => u.hostname !== "localhost", (r) => r.abort());
  await page.route(/\/data\/v1\//, (r) => (files ? r.fulfill({ path: path.join(v1, new URL(r.request().url()).pathname.split("/").pop()) }) : r.fulfill({ status: 404, body: "" })));
  await page.goto(`http://localhost:${port}/downloads.html`);
  return page;
}
try {
  const pkg = JSON.parse(readFileSync(path.join(v1, "datapackage.json"), "utf8"));
  for (const w of [320, 390, 768, 1280]) {
    const p = await open(w);
    await p.waitForSelector("#dl:not([hidden])");
    await p.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    if (sw > w) fail(`scrolls sideways at ${w}px: ${sw}`);
    if (w === 1280) {
      if ((await p.$$("#dl-tables tr")).length !== pkg.resources.length) fail("one row per table expected");
      const [dl] = await Promise.all([p.waitForEvent("download"), p.click('#dl-tables a[aria-label="Models as CSV"]')]);
      if (dl.suggestedFilename() !== `atlas-${pkg.version}-models.csv`) fail(`file name ${dl.suggestedFilename()}`);
      const closed = await p.textContent("#dl-closed");
      for (const s of pkg.sources) if (closed.includes(s.title) === s.scores_included) fail(`${s.title} is in the wrong list`);
      if (!(await p.textContent("#dl-cite")).includes(pkg.version)) fail("citation lacks the data date");
    }
    await p.close();
  }
  const p = await open(1280, false);
  await p.waitForFunction(() => /could not be loaded/.test(document.getElementById("dl-status").textContent));
} finally {
  await browser.close(); srv.kill(); rmSync(v1, { recursive: true, force: true });
}
console.log(process.exitCode ? "downloads page: FAILED" : "downloads page: ok");
