// speeds.html: the test command for the visitor's system, and the table of user-reported speeds.
// Data: data/user_speeds.json (tools/build_user_speeds.py).
(function () {
  "use strict";
  const CFG = window.ATLAS_CONFIG || {};
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const BACKEND = { llama_cpp_cpu: "Processor", llama_cpp_metal: "Graphics (Metal)", llama_cpp_cuda: "Graphics (CUDA)",
    llama_cpp_vulkan: "Graphics (Vulkan)", llama_cpp_rocm: "Graphics (ROCm)", llama_cpp_sycl: "Graphics (SYCL)" };
  const speed = (x) => (x == null ? "–" : x >= 100 ? Math.round(x).toLocaleString("en-US") : x.toFixed(1));

  // --- the command ---
  const file = "atlas_speedtest.py";
  const src = CFG.repoUrl ? `${CFG.repoUrl.replace("//github.com/", "//raw.githubusercontent.com/")}/main/speedtest/${file}` : "";
  const commands = { unix: `curl -LO ${src}\npython3 ${file}`, win: `curl.exe -LO ${src}\npy ${file}` };
  function pick(os) {
    for (const b of document.querySelectorAll("[data-os]")) b.setAttribute("aria-pressed", String(b.dataset.os === os));
    $("cmd").textContent = commands[os];
    $("copied").textContent = "";
  }
  if (src) {
    pick(/Win/.test(navigator.platform || navigator.userAgent) ? "win" : "unix");
    document.querySelector(".os-pick").onclick = (e) => { const b = e.target.closest("[data-os]"); if (b) pick(b.dataset.os); };
    $("copy").onclick = async () => {
      try { await navigator.clipboard.writeText($("cmd").textContent); $("copied").textContent = "Copied."; }
      catch { $("copied").textContent = "Copying is blocked here. Please select the text."; }
    };
    $("modes").innerHTML = `It downloads 4.0 GB of models, times them, and deletes them again. Add <code>--mode quick</code> for a
      0.4 GB test, or <code>--mode full</code> for a 20 GB one. <a href="${esc(src)}" target="_blank" rel="noopener">Read the script first</a> if you like.`;
  } else $("run").hidden = true; // anonymous copy: no link to the source

  // --- the table ---
  function draw(rows) {
    const words = $("q").value.toLowerCase().split(/\s+/).filter(Boolean);
    const hit = rows.filter((r) => { const t = `${r.cpu} ${r.gpu || ""} ${r.model}`.toLowerCase(); return words.every((w) => t.includes(w)); });
    $("count").textContent = hit.length ? `${hit.length} result${hit.length === 1 ? "" : "s"}` : "No report for this computer yet.";
    $("rows").innerHTML = hit.map((r) => `<tr>
      <td>${esc(r.gpu || r.cpu)}<div class="small muted">${r.gpu && !r.gpu.startsWith(r.cpu) ? esc(r.cpu) + ", " : ""}${esc(r.ram)} GB memory</div></td>
      <td>${esc(r.model.split("/").pop())}<div class="small muted">${esc(r.quant)}, ${esc(r.gb)} GB</div></td>
      <td>${esc(BACKEND[r.backend] || r.backend)}</td>
      <td class="num">${speed(r.write)}${r.range ? `<div class="small muted">${speed(r.range[0])} to ${speed(r.range[1])}</div>` : ""}</td>
      <td class="num">${speed(r.read)}</td><td class="num">${esc(r.reports)}</td></tr>`).join("");
  }
  fetch("data/user_speeds.json").then((r) => { if (!r.ok) throw new Error(`error ${r.status}`); return r.json(); }).then((d) => {
    $("empty").hidden = d.rows.length > 0;
    $("table").hidden = !d.rows.length;
    if (!d.rows.length) return;
    $("q").oninput = () => draw(d.rows);
    draw(d.rows);
  }).catch((e) => { $("empty").hidden = false; $("empty").textContent = `Could not load the reported speeds (${e.message}).`; });
  if (CFG.repoUrl) $("footer").insertAdjacentHTML("beforeend", ` <a href="${esc(CFG.repoUrl)}">Source code</a>.`);
})();
