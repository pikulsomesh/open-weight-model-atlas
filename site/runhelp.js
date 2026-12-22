// "How to run it": the step after picking a model, in plain words (Find a model page).
// Chat-style text models with a GGUF file open in free apps; everything else needs code,
// and the panel says so rather than sending a visitor to a file they cannot open.
// Sources: lmstudio.ai docs (Discover tab takes a full Hugging Face URL; macOS build needs Apple Silicon),
// huggingface.co/docs/hub/ollama (file name as tag), pocketpal-ai README (search and download GGUF from Hugging Face).
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const a = (u, t) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>`;
  const copy = (t, what) => `<span class="copy-row"><code>${esc(t)}</code><button type="button" data-copy="${esc(t)}" aria-label="Copy ${esc(what)}">Copy</button></span>`;

  // smaller = r is a compressed version of the file on the card.
  // r = the file's record, tier = device id, sub = task id, demo = true if the model runs on Try it live.
  function html(r, tier, sub, demo, smaller, level = 3) { // level = heading level that fits the page
    const repo = r.variant_repo_id || r.model_id, name = r.model_id.split("/").pop();
    const url = `https://huggingface.co/${repo}`, file = r.variant_file || "";
    const live = demo ? `<p>Want a quick look first? <a href="demo/#model=${encodeURIComponent(r.model_id)}">Try this model in your browser</a>.</p>` : "";
    const gated = r.gated_access ? `<p class="small">The publisher asks you to accept its terms on ${a(`https://huggingface.co/${r.model_id}`, "the model's page")} before you download it.</p>` : "";
    const head = `<h${level} id="run-h" tabindex="-1">How to run ${esc(name)}</h${level}>`;
    if (r.format !== "gguf" || !/^text\./.test(sub)) {
      return `${head}${live}<p>This one needs some programming. The atlas has no ready-to-open app file for it, so you run it with a few lines of Python.</p>
        <ol><li>Open ${a(url, "the model's page on Hugging Face")}. It is where the files are, and most pages include example code to copy.</li>
        <li>Check the license there before you use it in anything you publish or sell.</li></ol>${gated}`;
    }
    const note = smaller ? '<p class="small">The card shows the full-size original. These steps use a compressed file of the same model, which needs less memory and can score a little lower.</p>' : "";
    const fileLine = file ? ` Choose the file <code>${esc(file.split("/").pop())}</code>.` : "";
    if (tier === "phone_8g") {
      return `${head}${live}${note}<ol><li>Install ${a("https://github.com/a-ghorbani/pocketpal-ai", "PocketPal AI")}, a free app for iPhone and Android.</li>
        <li>In its Models menu, tap + and add a model from Hugging Face. Search for ${copy(repo, "the model name")}${fileLine}</li>
        <li>Load it and start chatting. It then works without internet.</li></ol>${gated}
        <p class="small muted">The atlas has not tested each model in this app, so a very new one may not load yet.</p>`;
    }
    // Ollama accepts the full file name as the tag; a file in a subfolder or in parts has no such tag.
    const cmd = file && !file.includes("/") && !/-of-\d+/.test(file) ? `ollama run hf.co/${repo}:${file}` : "";
    const ollama = cmd ? `<p>With ${a("https://ollama.com", "Ollama")} installed, one command downloads and starts it:</p>${copy(cmd, "the command")}` : "";
    if (/^(sbc|jetson)/.test(tier) && cmd) return `${head}${live}${note}${ollama}${gated}`;
    return `${head}${live}${note}<ol><li>Install ${a("https://lmstudio.ai", "LM Studio")}, a free app for Windows, Mac (M1 or newer) and Linux.</li>
      <li>Open its Discover tab and paste this address into the search bar: ${copy(url, "the address")}${fileLine}</li>
      <li>Download it, load it and start chatting. It then works without internet.</li></ol>${gated}
      ${ollama ? `<details class="small"><summary>Prefer the command line?</summary>${ollama}</details>` : ""}`;
  }
  document.addEventListener("click", async (e) => {
    const b = e.target.closest("[data-copy]"); if (!b) return;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Copied"; }
    catch { getSelection().selectAllChildren(b.previousElementSibling); b.textContent = "Press Ctrl+C or ⌘C"; }
    setTimeout(() => (b.textContent = "Copy"), 2500);
  });
  window.ATLAS_RUN = { html };
})();
