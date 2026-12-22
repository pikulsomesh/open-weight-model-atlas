// Small per-task data for the home page (data/atlas/lite/, written by tools/build_lite.py).
// Rebuilds {records, cells} in the shape of the full task file, with the fields the list and the
// cards use: per model the original file and the files picked for a device, not every variant.
//   ATLAS_LITE.head()       -> Promise<head.json>  (versions, references, tasks), null = no split files
//   ATLAS_LITE.load(sub)    -> Promise<{ records, cells }>
//   ATLAS_LITE.withFiles(sub) -> the same plus every quantized file and its speeds (context-length filter)
// Extra on a model's first record: best_score (best of all its files) and measured_speed /
// measured_quality (true if any file has a MEASURED number). Anything else about one model:
// ATLAS_MODELS.load(id) in modeldata.js.
(function () {
  "use strict";
  const MODEL = ["model_id", "role", "area", "sub_area", "family", "base_model", "release_date", "params_total",
    "params_active", "license_tier", "license_id", "license_treatment_note", "gated_access", "context_length", "same_as"];
  const MODEL_TEXT = new Set(["role", "area", "sub_area", "family", "base_model", "release_date", "license_tier", "license_id", "license_treatment_note", "same_as"]);
  const FILE = ["quant_method", "quant_type", "bits_per_weight", "quant_bits", "disk_gb", "min_mem_gb", "format", "variant_repo_id", "variant_file"];
  const FILE_TEXT = new Set(["format", "quant_method", "quant_type", "variant_repo_id", "variant_file"]);
  const FEAS = ["no", "fits", "tight", "unknown"];
  const cache = new Map();
  const once = (key, fn) => {
    if (!cache.has(key)) cache.set(key, fn().catch((e) => { cache.delete(key); throw e; })); // a failed load can be retried
    return cache.get(key);
  };
  async function getJson(url) {
    const r = await fetch(url);
    if (!r.ok) throw Object.assign(new Error(`${url} ${r.status}`), { status: r.status });
    return r.json();
  }
  const url = (sub, ext) => `data/atlas/lite/${sub.replace(/\./g, "__")}${ext}`;

  function fileRecord(row, S, sub, model) {
    const rec = { ...model, id: `${model.model_id}::${row[0]}` };
    FILE.forEach((k, i) => {
      const v = row[i + 1];
      rec[k] = v == null ? null : k === "variant_repo_id" && v === 0 ? model.model_id : FILE_TEXT.has(k) ? S[v] : v;
    });
    const lvl = row[FILE.length + 1], value = row[FILE.length + 2] ?? null;
    rec.norm_score = lvl == null ? {} : { [sub]: { value, evidence_level: S[lvl] } };
    return rec;
  }
  const speed = (s, S) => (s ? { value: s[0], metric: S[s[1]], evidence_level: S[s[2]], std: s[3], ...(s[4] != null && { low: s[4], high: s[5] }) } : null);
  // tools/build_lite.py NO_REASON: a "no" cell is tier + 100 * reason.
  const NO_REASON = ["memory", "format", "low_bit_only"];

  function unpack(d) {
    const S = d.s, sub = d.sub_area, records = [], cells = [];
    for (const [head, best, flags, files, rows] of d.models) {
      const model = {};
      MODEL.forEach((k, i) => (model[k] = head[i] == null ? null : MODEL_TEXT.has(k) ? S[head[i]] : head[i]));
      const recs = files.map((f) => fileRecord(f, S, sub, model));
      Object.assign(recs[0], { best_score: best, measured_speed: !!(flags & 1), measured_quality: !!(flags & 2) });
      records.push(...recs);
      for (const c of rows) {
        const cell = { sub_area: sub, model_id: model.model_id };
        if (typeof c === "number") { // no file for this device: -1 - tier = memory need unknown
          cells.push({ ...cell, compute_tier: d.tiers[c < 0 ? -1 - c : c % 100], feasibility: c < 0 ? "unknown" : "no", ...(c >= 0 && { no_reason: NO_REASON[Math.floor(c / 100)] }), best_variant_id: null, norm_score: null, speed: null });
          continue;
        }
        cells.push({ ...cell, compute_tier: d.tiers[c[0]], feasibility: FEAS[c[1]], best_variant_id: recs[c[2]].id,
          quant_label: c[3] == null ? null : S[c[3]], norm_score: c[4] ?? null, speed: speed(c[5], S), evidence_level: c[6] == null ? null : S[c[6]],
          ...(c[7] == null ? {} : { score_variant_id: recs[c[7]].id }) }); // only when the score belongs to another file
      }
    }
    return { records, cells };
  }

  function addFiles(base, d) {
    const S = d.s, sub = d.sub_area, first = new Map(), have = new Map(base.records.map((r) => [r.id, r]));
    for (const r of base.records) if (!first.has(r.model_id)) first.set(r.model_id, r);
    const records = base.records.slice(), alts = new Map();
    for (const [mid, files, cells] of d.models) {
      const { best_score, measured_speed, measured_quality, ...model } = first.get(mid);
      const ids = files.map(([row, context_length, speeds]) => {
        const id = `${mid}::${row[0]}`;
        let rec = have.get(id);
        if (!rec) records.push((rec = fileRecord(row, S, sub, model)));
        rec.context_length = context_length;
        rec.speed = Object.fromEntries(speeds.flatMap((s, i) => (s ? [[d.tiers[i], speed(s, S)]] : [])));
        return id;
      });
      for (const [tier, ...rest] of cells) alts.set(mid + "|" + d.tiers[tier], rest.map((i) => ids[i]));
    }
    return { records, cells: base.cells.map((c) => ({ ...c, alternatives: alts.get(c.model_id + "|" + c.compute_tier) || [] })) };
  }

  const head = () => once("head", () => getJson("data/atlas/head.json").catch((e) => { if (e.status === 404) return null; throw e; }));
  const load = (sub) => once(sub, () => getJson(url(sub, ".json")).then(unpack));
  const withFiles = (sub) => once(sub + "+", () => Promise.all([load(sub), getJson(url(sub, ".ctx.json"))]).then(([b, d]) => addFiles(b, d)));
  window.ATLAS_LITE = { head, load, withFiles };
  head().catch(() => {}); // start early; app.js awaits the same request
})();
