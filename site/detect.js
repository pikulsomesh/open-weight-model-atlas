// Best guess of the visitor's device class from what a browser exposes: CPU core count,
// navigator.deviceMemory (Chromium only, capped at 8 GB), the platform and the WebGL renderer.
// Browsers do not reveal total memory exactly, so the guess is always shown for confirmation.
// The confirmed device is saved (localStorage "atlas-device") and becomes the default on the
// Find a model page too.
(function () {
  "use strict";
  const KEY = "atlas-device";
  function gpuName() {
    try {
      const gl = document.createElement("canvas").getContext("webgl");
      const ext = gl && gl.getExtension("WEBGL_debug_renderer_info");
      return ext ? String(gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) || "") : "";
    } catch { return ""; }
  }
  // Returns { tier, alts: [tier ids of the same kind, other memory sizes], seen: [plain facts] }.
  function guess() {
    const n = navigator, ua = n.userAgent || "", plat = (n.userAgentData && n.userAgentData.platform) || n.platform || "";
    const cores = n.hardwareConcurrency || null, mem = n.deviceMemory || null, gpu = gpuName();
    const seen = [];
    if (cores) seen.push(`${cores} processor threads`);
    if (mem) seen.push(mem >= 8 ? "at least 8 GB of memory" : `about ${mem} GB of memory`);
    if (gpu) seen.push(`graphics: ${gpu.replace(/^ANGLE \((.*)\)$/, "$1").split(",").slice(0, 2).join(",").trim()}`);
    const mobile = /Android|iPhone|iPad|Mobile/i.test(ua) || (n.userAgentData && n.userAgentData.mobile);
    if (mobile) return { tier: "phone_8g", alts: [], kind: "a phone or tablet", seen };
    const mac = /Mac/i.test(plat) || /Macintosh/.test(ua);
    if (mac) return { tier: "apple_16g", alts: ["apple_8g"], kind: "a Mac", seen };
    if (/NVIDIA|GeForce|RTX|Radeon RX|Arc\(TM\) A/i.test(gpu)) return { tier: "gpu_8g", alts: ["gpu_16g", "cpu_4c_16g"], kind: "a computer with a graphics card", seen };
    if (/aarch64|arm/i.test(plat) && /Linux/i.test(ua) && (!cores || cores <= 4)) return { tier: mem && mem < 8 ? "sbc_4g" : "sbc_8g", alts: ["sbc_4g", "sbc_8g"], kind: "a small single-board computer", seen };
    return { tier: mem && mem < 8 ? "cpu_4c_8g" : "cpu_4c_16g", alts: ["cpu_4c_8g", "cpu_4c_16g"], kind: "a laptop or desktop", seen };
  }
  const saved = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const save = (t) => { try { localStorage.setItem(KEY, t); } catch { /* storage blocked */ } };
  // Plain example for a device class, where the data's own example names a test machine
  // or a chip that means little to a visitor.
  const PLAIN = {
    cpu_4c_16g: "A typical laptop or desktop with 16 GB of memory",
    cpu_4c_8g: "An entry-level laptop with 8 GB of memory",
    apple_16g: "MacBook or Mac mini with an M1 chip or newer, 16 GB of memory",
    apple_8g: "MacBook Air with an M1 chip or newer, 8 GB of memory",
    phone_8g: "A recent high-end phone with 8 GB of memory",
  };
  const example = (t) => (t ? PLAIN[t.id] || t.representative || "" : "");
  window.ATLAS_DEVICE = { guess, saved, save, example };
})();
