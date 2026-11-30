// Phase 6: plain JS, reads data/atlas.json only. No build step.
fetch("data/atlas.json")
  .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
  .then((atlas) => {
    document.getElementById("status").textContent =
      `${atlas.records.length} records · snapshot ${atlas.atlas_version}`;
  })
  .catch(() => {});
