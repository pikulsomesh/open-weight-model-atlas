// Offline test for site/guide.html ("How to pick a model"). Run: node tests/browser/guide_offline.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 9145 + Math.floor(Math.random() * 30);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch();
try {
  for (const width of [1200, 375]) {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    const errors = []; page.on("pageerror", (e) => errors.push(e.message));
    await page.goto(`http://localhost:${port}/guide.html`);
    await page.waitForSelector("#g-examples .g-ex", { state: "attached" });
    // Docs layout: one section at a time; the start page shows first.
    if (!(await page.isVisible("#start")) || await page.isVisible("#device")) fail("start section should show alone");
    await page.click('.doc-nav a[href="#license"]', { force: true }).catch(() => page.evaluate(() => { location.hash = "license"; }));
    if (width === 375) await page.evaluate(() => { location.hash = "license"; });
    await page.waitForSelector("#license.on");
    if (await page.isVisible("#start")) fail("start should hide when a section opens");
    const meta = await page.evaluate(async () => (await fetch("data/meta.json")).json());
    if ((await page.$$eval("#g-devices tbody tr", (r) => r.length)) !== meta.tiers.length) fail("one device row per tier");
    if ((await page.$$eval("#g-examples .g-ex", (r) => r.length)) !== 6) fail("six worked examples");
    // Every example links to the model finder with a q= hash it understands.
    const links = await page.$$eval("#g-examples .open a", (a) => a.map((x) => x.getAttribute("href")));
    if (links.length !== 6 || links.some((h) => !/^index\.html#q=[^,]+,[^,]+,(commercial|any)$/.test(h))) fail("example links: " + links);
    if ((await page.$$eval("#g-quant-tiles .tile", (t) => t.length)) < 3) fail("expected quantization tiles");
    if ((await page.$$eval("#g-lic .lic-guide-row", (r) => r.length)) !== 5) fail("five license tiers");
    const txt = await page.textContent("main");
    if (/A\/B license/.test(txt)) fail('write "commercially usable (license tier A or B)", not "A/B license"');
    if (!/commercially usable \(license tier A or B\)/.test(txt)) fail("license wording missing");
    if (/Loading/.test(await page.textContent("#g-status"))) fail("status never updated");
    if (!/guide\.html/.test(await page.getAttribute("nav a[aria-current]", "href"))) fail("nav should mark the guide");
    const over = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (over > 2) fail(`page scrolls sideways by ${over}px at ${width}px`);
    // The first example opens the model finder on the same device, task and license.
    if (width === 1200) {
      await page.evaluate(() => { location.hash = "examples"; });
      await page.waitForSelector("#examples.on");
      await page.click("#g-examples .g-ex:first-child .open a");
      await page.waitForSelector("#areas input:checked");
      const q = links[0].split("#q=")[1].split(",");
      const got = await page.evaluate(() => [document.querySelector("#hw input:checked")?.value, document.querySelector('#areas input[name="task"]:checked')?.value,
        document.querySelector("#lic-use input:checked")?.value === "commercial_ab" ? "commercial" : "any"]);
      if (got.join() !== q.map(decodeURIComponent).join()) fail(`finder opened on ${got} not ${q}`);
    }
    if (errors.length) fail("page errors: " + errors.join("; "));
    await page.close();
  }
} finally {
  await browser.close(); srv.kill();
}
if (!process.exitCode) console.log("guide offline test: OK");
