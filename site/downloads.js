// Data page: everything shown comes from data/v1/datapackage.json (tools/build_downloads.py).
(async function () {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const cfg = window.ATLAS_CONFIG || {};
  const base = new URL("data/v1/", location.href).href;
  const size = (b) => (b < 1e5 ? `${Math.max(1, Math.round(b / 1e3))} KB` : `${(b / 1e6).toFixed(1)} MB`);
  let p;
  try {
    const r = await fetch(base + "datapackage.json");
    if (!r.ok) throw new Error(r.status);
    p = await r.json();
  } catch {
    $("dl-status").textContent = "The file list could not be loaded. Reload the page to try again.";
    return;
  }
  // "repo:<path>" points into the code repository, whose address is only in config.js.
  const link = (path, text) => {
    const url = path.startsWith("repo:") ? (cfg.repoUrl ? `${cfg.repoUrl}/${path.slice(5)}` : "") : path;
    return url ? `<a href="${esc(url)}">${esc(text)}</a>` : esc(text);
  };
  const saveAs = (path) => `atlas-${p.version}-${path}`;

  $("dl-zip").href = base + p.bundle.path;
  $("dl-zip").download = `atlas-${p.version}-csv.zip`;
  $("dl-date").textContent = `CSV files in one zip, ${size(p.bundle.bytes)}. Data built ${p.version}.`;
  $("dl-tables").innerHTML = p.resources.map((r) => `<tr><td><strong>${esc(r.title)}</strong><br><span class="small muted">${esc(r.description)}</span></td>
    <td>${r.rows.toLocaleString("en-US")}</td>
    <td><a href="${base + r.path}" download="${saveAs(r.path)}" aria-label="${esc(r.title)} as CSV">CSV <span class="small muted">${size(r.bytes)}</span></a>
    <a href="${base + r.json.path}" download="${saveAs(r.json.path)}" aria-label="${esc(r.title)} as JSON">JSON <span class="small muted">${size(r.json.bytes)}</span></a></td></tr>`).join("");
  $("dl-columns").innerHTML = p.resources.map((r) => `<details><summary>${esc(r.title)} <span class="small muted">${r.schema.fields.length} columns</span></summary>
    <div class="table-wrap"><table><thead><tr><th scope="col">Column</th><th scope="col">Meaning</th></tr></thead><tbody>${
    r.schema.fields.map((f) => `<tr><td><code>${esc(f.name)}</code></td><td>${esc(f.description)}</td></tr>`).join("")}</tbody></table></div></details>`).join("");
  $("dl-code").textContent = `${p.resources.map((r) => base + r.path).join("\n")}

# Python: small models that fit a 16 GB PC and allow commercial use
import pandas as pd
base = "${base}"
models = pd.read_csv(base + "models.csv")
files = pd.read_csv(base + "files.csv")
fits = files[files.fit_cpu_4c_16g.isin(["fits", "tight"])]
ok = models[(models.group == "small") & models.license_tier.isin(["A", "B"])]
print(ok[ok.model_id.isin(fits.model_id)][["model_id", "main_task_id"]])`;
  $("dl-package").href = base + "datapackage.json";
  $("dl-sums").href = base + "SHA256SUMS";
  $("dl-open").innerHTML = p.sources.filter((s) => s.scores_included).map((s) => `<li>${link(s.path, s.credit || s.title)}</li>`).join("");
  $("dl-closed").innerHTML = p.sources.filter((s) => !s.scores_included).map((s) => `<li>${link(s.path, s.title)}</li>`).join("");

  if (cfg.archive) {
    $("dl-archive-name").textContent = cfg.archive.snapshot;
    $("dl-archive-link").href = `https://doi.org/${cfg.archive.doi}`;
    $("dl-archive-link").textContent = `doi.org/${cfg.archive.doi}`;
    $("dl-archive").hidden = false;
  }
  const c = cfg.citation || {}, [year] = p.version.split("-");
  const title = `Open-Weight Model Atlas (data of ${p.version})`;
  $("dl-cite").textContent = `${c.author || "Open-Weight Model Atlas"} (${year}). ${title} [Data set].${c.url ? ` ${c.url}` : ""}`;
  $("dl-bib").textContent = `@misc{openweightmodelatlas${year},
  author = {${c.bibAuthor || "Open-Weight Model Atlas"}},
  title  = {{${title}}},
  year   = {${year}},${c.url ? `\n  url    = {${c.url}},` : ""}
  note   = {Data set, CC BY 4.0}
}`;
  $("dl-copy").onclick = async () => {
    try { await navigator.clipboard.writeText($("dl-bib").textContent); $("dl-copied").textContent = "Copied."; }
    catch { $("dl-copied").textContent = "Copying is blocked here. Select the text above instead."; }
  };
  $("dl-status").hidden = true;
  $("dl").hidden = false;
})();
