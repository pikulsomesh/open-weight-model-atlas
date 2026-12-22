// When may two numbers be compared? The rules behind compare.html, with no page code, so they can be tested alone.
//  - Scores: same benchmark, same evidence level, same test settings. Self-reported results are never ranked.
//  - A lead counts only when the 95% ranges do not overlap (where a range is known).
//  - Speeds: same unit and evidence level, and more than SPEED_NOISE apart.
(function () {
  "use strict";
  // Generation speed varied by up to 27% (coefficient of variation) between runners of one label
  // (docs/project-knowledge/06_speed_protocol.md), so smaller gaps are not called.
  const SPEED_NOISE = 0.27;
  // Benchmarks scored as a share of N questions, for a range when the source gives none.
  const N_ITEMS = { ifeval: 541, gpqa_diamond: 198, bigcodebench_complete: 1140, longbench_v2: 503, mmmu_val: 900, mathvista: 1000, imagenet_top1: 50000 };
  const FRACTION = { fraction: 1, percent: 100 };

  const selfReported = (s) => /^self-reported|score source Self-reported|reported by the model's authors/i.test(s.settings || "");
  // Test settings without the parts that describe the model or the result rather than the test.
  function protocol(s) {
    return String(s.settings || "")
      .replace(/95% CI \[[^\]]*\]|votes [\d,]+|model_version [^;]+|stderr [\d.]+|precision [^;]+|img_size [^;]+|revision [^;]+/g, "")
      .replace(/;(fp32|fp16|bf16|int8dyn)\s*$/, "").replace(/[;\s]+/g, " ").trim();
  }
  // Shares go to percent so that 0.52 and 52% line up; everything else keeps its unit.
  function normal(s) {
    const f = FRACTION[s.unit];
    return f ? { value: (s.value / f) * 100, unit: "%", scale: 100 / f } : { value: s.value, unit: s.unit, scale: 1 };
  }
  // 95% range on the normalized scale, or null when nothing supports one.
  function range(s) {
    const { value: v, unit, scale } = normal(s), t = s.settings || "";
    const ci = /95% CI \[(-?[\d.]+), (-?[\d.]+)\]/.exec(t);
    if (ci) return [ci[1] * scale, ci[2] * scale];
    const se = /stderr ([\d.]+)/.exec(t);
    if (se && +se[1] > 0) return [v - 196 * se[1], v + 196 * se[1]]; // stderr is given as a share
    const n = N_ITEMS[s.metric];
    if (n && unit === "%") { const p = v / 100, h = 196 * Math.sqrt(Math.max(0, p * (1 - p)) / n); return [v - h, v + h]; }
    return null;
  }

  // scores: one raw score or null per model, all of one metric.
  // -> { marks: ["best" | "level" | "", ...], note, ranged }
  function judgeScores(scores) {
    const marks = scores.map(() => "");
    const have = scores.map((s, i) => ({ s, i })).filter((x) => x.s && x.s.value != null);
    if (have.length < 2) return { marks, note: "" };
    const no = (note) => ({ marks, note });
    if (new Set(have.map((x) => x.s.evidence_level)).size > 1) return no("Not ranked: some of these were measured here and some were published elsewhere.");
    if (have.some((x) => selfReported(x.s))) return no("Not ranked: at least one score was reported by the model's own makers.");
    if (new Set(have.map((x) => normal(x.s).unit)).size > 1 || new Set(have.map((x) => protocol(x.s))).size > 1) return no("Not ranked: the test settings differ.");
    const up = have[0].s.higher_is_better !== false;
    const rows = have.map((x) => ({ i: x.i, v: normal(x.s).value, r: range(x.s) })).sort((a, b) => (up ? b.v - a.v : a.v - b.v));
    const top = rows[0];
    const ties = rows.slice(1).filter((x) => x.v === top.v || (top.r && x.r && (up ? x.r[1] >= top.r[0] : x.r[0] <= top.r[1])));
    if (ties.length) { [top, ...ties].forEach((x) => (marks[x.i] = "level")); return { marks, note: "Too close to call: the margins of error overlap." }; }
    marks[top.i] = "best";
    return { marks, note: rows.every((x) => x.r) ? "" : "No margin of error is known for this test, so treat small gaps as a tie." };
  }

  const LOWER_SPEED = new Set(["rtf", "s_per_image", "s_per_video"]);
  function judgeSpeed(speeds) {
    const marks = speeds.map(() => "");
    const have = speeds.map((s, i) => ({ s, i })).filter((x) => x.s && x.s.value > 0);
    if (have.length < 2) return { marks, note: "", ratio: null };
    if (new Set(have.map((x) => x.s.metric)).size > 1) return { marks, note: "Not ranked: these speeds use different units.", ratio: null };
    if (new Set(have.map((x) => x.s.evidence_level)).size > 1) return { marks, note: "Not ranked: some speeds are measured and some are predicted.", ratio: null };
    const low = LOWER_SPEED.has(have[0].s.metric);
    const rows = have.map((x) => ({ i: x.i, q: low ? 1 / x.s.value : x.s.value })).sort((a, b) => b.q - a.q);
    const ties = rows.filter((x) => rows[0].q / x.q <= 1 + SPEED_NOISE);
    if (ties.length > 1) { ties.forEach((x) => (marks[x.i] = "level")); return { marks, note: "Too close to call: speed varies by about a quarter between similar machines.", ratio: null }; }
    marks[rows[0].i] = "best";
    return { marks, note: "", ratio: rows[0].q / rows[1].q, second: rows[1].i };
  }

  // Plain sizes: the smallest wins if it is at least 5% below the next.
  function judgeLeast(values) {
    const marks = values.map(() => "");
    const rows = values.map((v, i) => ({ v, i })).filter((x) => x.v != null).sort((a, b) => a.v - b.v);
    if (rows.length > 1 && rows[0].v <= 0.95 * rows[1].v) marks[rows[0].i] = "best";
    return { marks, note: "" };
  }
  window.ATLAS_RULES = { normal, range, protocol, selfReported, judgeScores, judgeSpeed, judgeLeast, SPEED_NOISE };
})();
