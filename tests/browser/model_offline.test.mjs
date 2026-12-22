// Offline test for the one-model page (site/model.html) on small synthetic data files, in the shape
// tools/split_atlas.py and tools/build_model_links.py write. Run: node tests/browser/model_offline.test.mjs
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

const src = [{ id: "S1", url: "https://huggingface.co/acme/Tiny-1B", title: "Hub metadata", kind: "hf_api", accessed: "2026-12-01" },
  { id: "S2", url: "repo:actions/runs/1", title: "Test run", kind: "bench_run", accessed: "2026-12-01" }];
const fit = (small, big) => ({ sbc_4g: small, phone_8g: "no", cpu_4c_16g: "fits", gpu_16g: big });
const rec = (o) => ({ model_id: "acme/Tiny-1B", role: "edge", variant_repo_id: "acme/Tiny-1B", variant_file: null, family: "acme/tiny", base_model: null,
  area: "text", sub_area: "text.chat", secondary_sub_areas: ["text.reasoning"], release_date: "2026-05-02", params_total: 1e9, params_active: 1e9,
  quant_method: "gguf", native_low_bit: false, context_length: 32768, license_id: "Apache-2.0", license_tier: "A", license_conditions: [],
  license_use_cases: { saas: "allowed" }, raw_scores: {}, norm_score: {}, quality_retained_pct: null, speed: {}, evidence: { min_mem_gb: "PREDICTED", params_total: "PUBLISHED" },
  sources: src, last_checked: "2026-12-18", notes: null, ...o });
const q = (t, bpw, disk, f, extra = {}) => rec({ id: `acme/Tiny-1B::gguf-${t.toLowerCase()}`, quant_type: t, bits_per_weight: bpw, disk_gb: disk, min_mem_gb: disk + 0.6,
  variant_repo_id: "quants/Tiny-1B-GGUF", variant_file: `Tiny-1B-${t}.gguf`, compute_fit: f, ...extra });
const records = [
  rec({ id: "acme/Tiny-1B::bf16", quant_method: "none", quant_type: "bf16", bits_per_weight: 16, disk_gb: 2, min_mem_gb: 2.6, compute_fit: fit("no", "fits"),
    raw_scores: { ifeval: { metric: "ifeval", value: 0.612, unit: "fraction", higher_is_better: true, evidence_level: "PUBLISHED", settings: "0-shot <b>x</b>", as_of: "2026-06-01", source: "S1" } },
    norm_score: { "text.chat": { value: 61.2, evidence_level: "PUBLISHED", coverage: 0.5, method: "ratio_v1" } } }),
  q("Q8_0", 8.5, 1.1, fit("no", "fits")),
  // Q3_K_M averages more than 4 bits here, as in real small models; its name is what counts.
  q("Q3_K_M", 4.2, 0.5, fit("fits", "fits")),
  q("Q4_K_M", 5, 0.7, fit("no", "fits"), { speed: { cpu_4c_16g: { value: 41.234, std: 0.5, metric: "gen_tok_s", evidence_level: "MEASURED", hardware: "Test CPU", source: "S2" } },
    quality_retained_pct: { value: 96.4, evidence_level: "MEASURED", vs: "acme/Tiny-1B::bf16", metric: "m" } }),
];
const cell = (task, tier, best, alt = []) => ({ sub_area: task, model_id: "acme/Tiny-1B", compute_tier: tier, feasibility: best ? "fits" : "no",
  best_variant_id: best && `acme/Tiny-1B::${best}`, alternatives: alt.map((a) => `acme/Tiny-1B::${a}`), run: best ? { backend: "llama.cpp (CPU)", command: "llama-cli -m <file.gguf> -t <cores> -c 4096" } : null });
// The data names the file per device and task (pick_file in pipeline/build.py); the page shows that one.
const allq = ["gguf-q3_k_m", "gguf-q4_k_m", "gguf-q8_0"], named = { "text.chat": "gguf-q4_k_m", "text.reasoning": "gguf-q8_0" };
const others = (t) => allq.filter((f) => f !== named[t]);
const cells = ["text.chat", "text.reasoning"].flatMap((t) => [cell(t, "sbc_4g", "gguf-q3_k_m"), cell(t, "phone_8g", null), cell(t, "cpu_4c_16g", named[t], others(t)), cell(t, "gpu_16g", named[t], others(t))]);
const tiny = { records, cells };
const unscored = { records: [rec({ id: "acme/Big-90B::bf16", model_id: "acme/Big-90B", variant_repo_id: "acme/Big-90B", role: "reference", quant_method: "none", quant_type: "bf16", params_total: 9e10,
  disk_gb: 180, min_mem_gb: 181, license_tier: "E", compute_fit: { gpu_16g: "no" }, secondary_sub_areas: [] })], cells: [] };
const index = { atlas_version: "2026-12", generated_at: "2026-12-21T00:00:00Z", sub_areas: {},
  references: [{ sub_area: "text.chat", frontier: "overall", model_id: "acme/Big-90B", reference_scope: "open_sota" }],
  models: [["acme/Tiny-1B", "text", 1e9, "edge", "text.chat", 1], ["acme/Big-90B", "text", 9e10, "reference", "text.chat", 0]] };
const links = { "acme/Tiny-1B": { base: [["gone/Base"]], derived: { n: 14, top: [["x/Tune", 1e9, "D", "text.chat", null, null, "edge"]] },
  features: { tools: true, thinking: null, json: null, from: { tools: "template" }, read: "2026-12-22" },
  languages: { names: ["English", "German"], from: "base" } } };

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.route(/\/data\/atlas\/index\.json$/, (r) => r.fulfill({ json: index }));
  await page.route(/\/data\/models\/..\.json$/, (r) => r.fulfill({ json: { "acme/Tiny-1B": tiny, "acme/Big-90B": unscored } }));
  await page.route(/\/data\/links\/..\.json$/, (r) => r.fulfill({ json: links }));
  const open = async (qs) => { await page.goto(`http://localhost:${port}/model.html${qs}`); await page.waitForSelector("#model h1"); };
  const text = (sel) => page.textContent(sel);

  await open("?id=acme/Tiny-1B&hw=cpu_4c_16g");
  await page.waitForSelector("#family");
  if (!/Tiny-1B/.test(await page.title())) fail("page title should name the model");
  if (!/chat and writing, published by acme in May 2026/.test(await text(".m-sum"))) fail("summary sentence: " + await text(".m-sum"));
  // Suggested file: the one the data names, as on the home page; the larger file is offered too.
  const box = await text("#device");
  if (!/Yes, it fits/.test(box) || !/File to getQ4_K_M/.test(box.replace(/\s+/g, " ").replace("get ", "get"))) fail("device box should suggest Q4_K_M: " + box);
  if (!/Score of the original model/.test(await text("#tasks"))) fail("the task card should say that the score is the original model's");
  if (!/Q8_0/.test(box)) fail("device box should offer the larger file that fits");
  if (!/41\.2 ± 0\.5\d* tokens per second MEASURED/.test(box.replace(/\s+/g, " "))) fail("measured speed with its spread should show: " + box);
  if (!/llama-cli -m Tiny-1B-Q4_K_M\.gguf -t 4/.test(box)) fail("command should name the real file");
  // The way back keeps task, device and license choice; an odd license value is dropped.
  await open("?id=acme/Tiny-1B&hw=cpu_4c_16g&lic=ABCD");
  if (!/hw=cpu_4c_16g&lic=ABCD$/.test(await page.getAttribute("#back", "href"))) fail("back link should keep the license choice");
  await open("?id=acme/Tiny-1B&hw=cpu_4c_16g&lic=%22x");
  if (/lic=/.test(await page.getAttribute("#back", "href"))) fail("back link should drop an unknown license value");
  // Reasoning asks for the 8-bit file when it fits.
  await open("?id=acme/Tiny-1B&hw=cpu_4c_16g&task=text.reasoning");
  if ((await text(".m-facts dd a")) !== "Q8_0") fail("reasoning should suggest Q8_0");
  // Changing the device updates the answer and the address.
  await page.selectOption("#hw", "sbc_4g");
  if (!page.url().includes("hw=sbc_4g") || !page.url().includes("id=acme/Tiny-1B")) fail("device should be kept in a readable URL: " + page.url());
  if (!/clear loss of quality/.test(await text("#device"))) fail("a file under 4 bits needs a warning");
  await page.selectOption("#hw", "phone_8g");
  if (!/^No\./.test((await text(".m-verdict")).trim())) fail("phone should say No with a reason");
  // Scores name their source and evidence level; data is escaped.
  const sc = await text("#scores");
  if (!/61\.2%/.test(sc) || !/PUBLISHED/.test(sc) || !/Hub metadata/.test(sc)) fail("score row should show value, evidence and source");
  if (await page.$("#scores b")) fail("settings text must be escaped");
  if (!/61%/.test(await text("#tasks")) || !/No score yet/.test(await text("#tasks"))) fail("task cards should show the score, and say when there is none");
  if ((await page.$$("#files tbody tr")).length !== 4) fail("all files should be listed");
  if (!/Can I use it for/.test(await text("#license")) || !/not legal advice/i.test(await text("#license"))) fail("license card missing");
  const fam = await text("#family");
  if (!/not in the atlas/.test(fam) || !/and 13 more/.test(fam)) fail("family should mark a base outside the atlas and count hidden models");
  // Smallest machine per kind; stated features keep "not stated" apart from "no".
  const need = await text("#machine");
  if (!/Raspberry Pi or similar: 4 GB, with the Q3_K_M/.test(need) || !/graphics card: 16 GB, with the Q8_0/.test(need) || /Phone/.test(need)) fail("smallest machines: " + need);
  const feat = await text("#features");
  if (!/✓ Yes/.test(feat) || !/Not stated/.test(feat) || !/English, German/.test(feat) || !/stated by the model it is built on/.test(feat) || !/not tested/.test(feat)) fail("features: " + feat);
  await page.setViewportSize({ width: 375, height: 800 });
  await page.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
  const sw = await page.evaluate(() => document.documentElement.scrollWidth);
  if (sw > 375) fail("horizontal page scroll at phone width: " + sw);
  // A larger comparison model has no device rows and an unchecked license.
  await open("?id=acme/Big-90B");
  if (await page.$("#device, #devices")) fail("comparison models have no per-device rows");
  if (!/too big/.test(await text(".m-sum")) || !/not checked its license/.test(await text(".m-sum"))) fail("comparison model summary: " + await text(".m-sum"));
  if (!/None of the \d+ device types/.test(await text("#machine")) || !/181 GB/.test(await text("#machine")) || !/56 GB/.test(await text("#machine"))) fail("memory estimate when nothing fits: " + await text("#machine"));
  // Letter case is forgiven; an unknown model gets close matches.
  await open("?id=ACME/tiny-1b");
  if ((await text("#model h1")) !== "Tiny-1B") fail("letter case in the address should not matter");
  await open("?id=other/tiny");
  if (!/not in the atlas/.test(await text("#model h1")) || !(await page.$('#model a[href="model.html?id=acme/Tiny-1B"]'))) fail("unknown model should offer close matches");
  await open("");
  if (!/No model chosen/.test(await text("#model h1"))) fail("no id should say so");
  if (errors.length) fail("page errors: " + errors.join(" | "));
  console.log(process.exitCode ? "model page test FAILED" : "model page test passed");
} finally { await browser.close(); srv.kill(); }
