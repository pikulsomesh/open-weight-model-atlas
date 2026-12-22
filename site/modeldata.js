// One model by id, for pages that need a few models rather than a whole task file
// (compare.html, model.html). Data: data/models/<shard>.json, written by tools/split_atlas.py;
// falls back to data/atlas.json, then data/sample_atlas.json, when the split files are absent (local runs).
//   ATLAS_MODELS.load(id)  -> Promise<{ id, records, cells } | null>   every variant, every task and device
//   ATLAS_MODELS.list()    -> Promise<[[id, area, params_total, role, sub_area, has_score]]>
//   ATLAS_MODELS.index()   -> Promise<index.json>   (versions, references, tasks)
//   ATLAS_MODELS.meta()    -> Promise<meta.json>    (task and device names)
(function () {
  "use strict";
  const N_SHARDS = 256; // keep in step with N_MODEL_SHARDS in tools/split_atlas.py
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
  // FNV-1a (32-bit) of the UTF-8 id, modulo the shard count, as two hex digits.
  function shardOf(id) {
    let h = 0x811c9dc5;
    for (const b of new TextEncoder().encode(id)) h = Math.imul(h ^ b, 0x01000193) >>> 0;
    return (h % N_SHARDS).toString(16).padStart(2, "0");
  }
  const missing = (e) => { if (e.status === 404) return null; throw e; };
  const whole = () => once("whole", async () => {
    const a = (await getJson("data/atlas.json").catch(missing)) || { ...(await getJson("data/sample_atlas.json")), sample: true };
    const models = new Map(), tasks = {};
    const at = (id) => { if (!models.has(id)) models.set(id, { id, records: [], cells: [] }); return models.get(id); };
    for (const r of a.records) { at(r.model_id).records.push(r); (tasks[r.sub_area] ||= {}); }
    for (const c of a.cells) at(c.model_id).cells.push(c);
    const { records, cells, ...head } = a;
    const rows = [...models.values()].filter((m) => m.records.length).map(({ id, records: rs }) =>
      [id, rs[0].area, rs[0].params_total, rs[0].role, rs[0].sub_area, rs.some((r) => Object.keys(r.raw_scores || {}).length) ? 1 : 0]);
    return { index: { ...head, sub_areas: tasks, models: rows }, models };
  });
  const split = () => once("split", () => getJson("data/atlas/index.json").catch(missing)); // null = no split files here
  const index = async () => (await split()) || (await whole()).index;
  const list = async () => (await index()).models;
  // Reads the shard only, not index.json. Every shard exists in a built site, so a 404 means no split files.
  async function load(id) {
    const s = shardOf(id);
    const shard = await once("shard " + s, () => getJson(`data/models/${s}.json`).catch(missing));
    if (!shard) return (await whole()).models.get(id) || null;
    return shard[id] ? { id, ...shard[id] } : null;
  }
  const meta = () => once("meta", () => getJson("data/meta.json"));
  window.ATLAS_MODELS = { load, list, index, meta, shardOf };
})();
