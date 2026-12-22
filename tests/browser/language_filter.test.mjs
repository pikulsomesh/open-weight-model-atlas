// Offline test for the Language filter (site/languages.js) on the sample atlas with a small language file.
// Run: node tests/browser/language_filter.test.mjs
import { createRequire } from "node:module";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const port = 8970 + Math.floor(Math.random() * 100);
const srv = spawn("python3", ["-m", "http.server", String(port), "-d", path.join(root, "site")], { stdio: "ignore" });
await new Promise((r) => setTimeout(r, 700));
const fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const LANGS = { names: { en: "English", hi: "Hindi", de: "German" }, not_applicable: ["speech.asr"], models: {
  "example-org/chat-1b": { l: ["en", "hi"], t: { en: "atlas" } }, "example-org/chat-3b": { l: ["en"], s: ["de"], t: { de: "card" } }, "example-org/chat-8b": { b: ["hi"] } } };
const browser = await chromium.launch();
try {
  const open = async (hash, langs = LANGS) => {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    page.errors = []; page.asked = 0;
    page.on("pageerror", (e) => page.errors.push(e.message));
    await page.route(/\/data\/atlas(\.json|\/index\.json)$/, (r) => r.fulfill({ status: 404, body: "" }));
    await page.route(/\/data\/languages\.json$/, (r) => { page.asked++; return langs ? r.fulfill({ json: langs }) : r.fulfill({ status: 500, body: "" }); });
    await page.goto(`http://localhost:${port}/${hash}`);
    await page.waitForSelector("#matrix th, #matrix td", { state: "attached" });
    return page;
  };
  const models = (page) => page.$$eval("#matrix tbody th a[title]", (a) => a.map((x) => x.title).sort());

  // The file is not fetched until the options are opened; then the list shows counts for this task.
  let p = await open("#task=text.chat&hw=all");
  if (p.asked) fail("the language file should load only when it is needed");
  await p.click("details.f-more summary");
  await p.waitForSelector('#lang option[value="hi"]', { state: "attached" });
  if (!/English \(2\)/.test(await p.textContent("#lang"))) fail("options should count models: " + await p.textContent("#lang"));
  await p.selectOption("#lang", "hi");
  if ((await models(p)).join() !== "example-org/chat-1b") fail("Hindi should keep only the model whose publisher lists it: " + await models(p));
  if (!p.url().includes("lang=hi")) fail("language should be kept in the link");
  let note = await p.textContent("#lang-note");
  if (!/publisher says/.test(note) || !/left out/.test(note) || !/English tests/.test(note)) fail("note should say what the filter rests on: " + note);
  await p.click('#chips [data-drop="lang"]');
  if (p.url().includes("lang=") || await p.isVisible("#lang-note")) fail("the chip should remove the filter and its note");
  if (p.errors.length) fail("page errors: " + p.errors.join(" | "));

  // A shared link filters from the start; a language read from the card's text counts, a test result is named.
  p = await open("#task=text.chat&hw=all&lang=de");
  if ((await models(p)).join() !== "example-org/chat-3b") fail("a link with lang= should filter: " + await models(p));
  if (!/has a test result in German reported by the publisher/.test(await p.textContent("#lang-note"))) fail("note should count test results");
  // Tasks where language does not matter ignore the filter and hide it.
  await p.goto(`http://localhost:${port}/#task=speech.asr&hw=all&lang=de`);
  await p.waitForFunction(() => document.querySelector("#matrix tbody th a[title*='asr']"));
  if (await p.$('#chips [data-drop="lang"]')) fail("the filter should not apply where language does not matter");
  if (!(await p.$eval("#lang-group", (e) => e.hidden))) fail("the menu should be hidden where language does not matter");
  // No data: say so, and do not empty the list.
  p = await open("#task=text.chat&hw=all&lang=de", null);
  if (!/did not load/.test(await p.textContent("#lang-note")) || (await models(p)).length < 2) fail("a failed load should be said, with the list unfiltered");
} finally {
  await browser.close();
  srv.kill();
}
if (!process.exitCode) console.log("language filter: ok");
