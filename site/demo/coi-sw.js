// Cross-origin isolation for a static host. GitHub Pages cannot set the
// COOP/COEP headers that browsers require before they allow SharedArrayBuffer,
// and without it WebAssembly inference runs on a single thread. This service
// worker adds the two headers to this site's own responses. COEP is
// "credentialless", so model files (Hugging Face) and the runtime (jsDelivr)
// still load without needing extra headers from those hosts.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.cache === "only-if-cached" && req.mode !== "same-origin") return;
  if (new URL(req.url).origin !== self.location.origin) return;
  e.respondWith((async () => {
    const res = await fetch(req);
    if (res.status === 0 || res.type === "opaque") return res;
    const h = new Headers(res.headers);
    h.set("Cross-Origin-Opener-Policy", "same-origin");
    h.set("Cross-Origin-Embedder-Policy", "credentialless");
    h.set("Cross-Origin-Resource-Policy", "same-origin");
    return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
  })());
});
