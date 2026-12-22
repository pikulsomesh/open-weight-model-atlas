// Mixture-of-experts models too big to load whole (Find a model page, notes under the top picks).
// Two separate modes, never counted as a fit and never ranked with the models that fit:
//   gpu  = expert weights in the PC's main memory, everything else on the graphics card
//   disk = expert weights read from the SSD when a word needs them
// Rule, inputs and evidence: docs/moe_partial_memory.md. Sizes come from data/moe.json (exact bytes from
// each 4-bit file's header, tools/build_moe_fit.py). A model without a file there is not listed.
(function () {
  "use strict";
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const MODE = { gpu: "gpu", cpu: "disk", apple: "disk", jetson: "disk" }; // phones and Raspberry Pi: storage too slow, no common app
  const SHOW = 5;
  let data;
  const load = () => (data ||= fetch("data/moe.json").then((r) => (r.ok ? r.json() : null)).catch(() => null));

  // f = {file_gb, expert_gb, lookup_gb, active_share}, need = conversation memory + working overhead (GB).
  // lookup_gb is a table read a few rows at a time from the SSD, so it takes no memory (tools/build_moe_fit.py).
  // Returns null when the model fits whole or not at all; else { mode, moved_gb, speed: [low, high] | null }.
  function fit(f, tier, ram, need, rule) {
    const mode = MODE[tier.class], u = tier.usable_mem_gb;
    const other = f.file_gb - f.expert_gb - (f.lookup_gb || 0); // used by every word
    if (!mode || u == null || other + f.expert_gb + need <= u) return null;
    const room = rule.fits_fraction * u - other - need; // left for experts next to the always-used part
    if (room < 0) return null;
    const moved = Math.max(0, f.expert_gb - room); // experts that do not fit beside it
    const active = f.expert_gb * f.active_share, away = active * (moved / f.expert_gb);
    if (mode === "gpu") {
      if (moved > rule.fits_fraction * (ram - rule.ram_reserved_gb)) return null;
      const s = rule.gpu_speed;
      return { mode, moved_gb: moved, speed: s ? [0, 1].map((i) => 1 / (away / s.ram_gb_s[i] + (other + active - away) / s.vram_gb_s[i])) : null };
    }
    if (room < rule.min_cached_share * f.expert_gb) return null;
    const s = rule.disk_speed;
    return { mode, moved_gb: moved, speed: s ? [0, 1].map((i) => 1 / ((other + active) / s.ram_gb_s[i] + (away * s.miss_factor[i]) / s.ssd_gb_s[i])) : null };
  }
  const gb = (v) => (v >= 10 ? Math.round(v) : v.toFixed(1)) + " GB";
  const num = (v) => (v >= 10 ? Math.round(v) : v >= 1 ? v.toFixed(1).replace(/\.0$/, "") : v.toFixed(1));

  // list = [{ id, name, href, need, score, scoreLevel, badge }]; o = { tier, ram, onRam, ev }
  async function draw(box, list, o) {
    const mode = MODE[o.tier.class];
    box.querySelector(".moe-off")?.remove();
    if (!mode) return;
    const my = (draw.seq = (draw.seq || 0) + 1);
    const d = await load();
    if (!d || my !== draw.seq) return;
    const hits = (ram) => list.map((m) => ({ ...m, f: d.models[m.id] })).filter((m) => m.f)
      .map((m) => ({ ...m, r: fit(m.f, o.tier, ram, m.need, d.rule) })).filter((m) => m.r);
    const opts = d.rule.ram_options, all = hits(o.ram);
    if (!all.length && !(mode === "gpu" && hits(Math.max(...opts)).length)) return;
    const scored = all.filter((m) => m.score != null).sort((a, b) => b.score - a.score), rest = all.length - scored.length;
    const row = (m) => `<li><a href="${esc(m.href)}">${esc(m.name)}</a> ${m.badge}
        <span class="moe-facts">Quality up to ${Math.round(m.score)}% ${o.ev(m.scoreLevel)} · 4-bit file ${gb(m.f.file_gb)}, of which about ${gb(m.r.moved_gb)} ${mode === "gpu" ? "goes to main memory" : "stays on the SSD"}
        · ${m.r.speed ? `about ${num(m.r.speed[0])} to ${num(m.r.speed[1])} tokens a second ${o.ev("PREDICTED")}` : "speed not estimated yet"}</span></li>`;
    const el = document.createElement("details");
    el.className = "moe-off small";
    el.open = draw.open || false;
    el.innerHTML = `<summary>Bigger models that could run here partly outside ${mode === "gpu" ? "the graphics card" : "memory"}${all.length ? `: ${all.length}` : ""} ${o.ev("PREDICTED")}</summary>
      <p>These are mixture-of-experts models: only a few of their many parts ("experts") work on each word. ${mode === "gpu"
        ? "The experts can sit in the PC's main memory while the rest runs on the graphics card."
        : "The experts that do not fit in memory can stay on the SSD and be read when needed."} The atlas does not count this as a fit, so these models are not in the picks or the counts above.</p>
      ${mode === "gpu" ? `<label class="moe-ram">Main memory in this PC, besides the graphics card <select>${opts.map((v) => `<option value="${v}"${v === o.ram ? " selected" : ""}>${v} GB</option>`).join("")}</select></label>` : ""}
      ${scored.length ? `<ul>${scored.slice(0, SHOW).map(row).join("")}</ul>` : `<p>${all.length ? "None of them has a quality score for this task yet." : "None with this much main memory."}</p>`}
      ${scored.length > SHOW || (scored.length && rest) ? `<p class="muted">Not shown: ${[scored.length > SHOW ? `${scored.length - SHOW} with a lower score` : "", rest ? `${rest} without a score` : ""].filter(Boolean).join(" and ")}.</p>` : ""}
      <p><strong>Before you try:</strong> ${mode === "gpu"
        ? "long prompts take noticeably longer to read than on the card alone, and other programs must leave the main memory free."
        : "expect slow replies and a long wait before the first word. In the atlas's test, Qwen3 30B with 12 GB of memory and a slow cloud disk wrote about 4 tokens a second but read the prompt at only about 2, so a one-page prompt would take minutes ${o.ev("MEASURED")}. It needs a built-in SSD; a hard disk, USB stick or memory card is far too slow. A smaller model that fits is the better choice for everyday use."}
      Scores are for the full-size model, so the 4-bit file can score lower. <a href="guide.html#moe">How this is worked out and how to start it</a>.</p>`;
    el.addEventListener("toggle", () => (draw.open = el.open));
    el.querySelector("select")?.addEventListener("change", (e) => { draw.focus = true; o.onRam(+e.target.value); });
    box.append(el);
    if (draw.focus) { draw.focus = false; el.querySelector("select")?.focus({ preventScroll: true }); }
  }
  // Drop a box still being prepared for an earlier choice.
  const cancel = () => { draw.seq = (draw.seq || 0) + 1; };
  window.ATLAS_MOE = { draw, fit, cancel };
})();
