"""Local HTTP API for the hot-swap engine (docs/hotswap_contract.md §6).

    python -m router.hotswap.server                    # real models (downloads on first use)
    python -m router.hotswap.server --mock             # fake workers, realistic timings, no downloads
    python -m router.hotswap.server --allow-origin https://<user>.github.io   # let the live site drive it

Binds 127.0.0.1 only. CORS: localhost origins by default; add the site origin with --allow-origin.
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import re
import sys
import tempfile
import threading
import time
import uuid
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .engine import Engine
from .errors import task_name
from .planner import INPUT_KIND
from .session import STRATEGIES
from .slots import POLICIES, PREFETCH

LOCAL_ORIGIN = re.compile(r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$")


def _decode_parts(content, tmp: Path) -> tuple[str, list[dict]]:
    """OpenAI content parts -> (text, attachments saved to files)."""
    if isinstance(content, str):
        return content, []
    text, atts = [], []
    for p in content or []:
        t = p.get("type")
        if t == "text":
            text.append(p.get("text", ""))
        elif t == "image_url":
            url = (p.get("image_url") or {}).get("url", "")
            m = re.match(r"data:image/(\w+);base64,(.*)", url, re.DOTALL)
            if m:
                f = tmp / f"up_{uuid.uuid4().hex[:8]}.{m.group(1).replace('jpeg', 'jpg')}"
                f.write_bytes(base64.b64decode(m.group(2)))
                atts.append({"kind": "image", "path": str(f)})
        elif t == "input_audio":
            a = p.get("input_audio") or {}
            f = tmp / f"up_{uuid.uuid4().hex[:8]}.{a.get('format', 'wav')}"
            f.write_bytes(base64.b64decode(a.get("data", "")))
            atts.append({"kind": "audio", "path": str(f)})
    return "\n".join(text).strip(), atts


def _answer_text(res, sid: str) -> str:
    out = []
    for st in res.steps:
        if st.error:
            out.append(f"{task_name(st.route).capitalize()}: {st.error}")
        elif st.artifact:
            out.append(f"[{st.artifact['kind']} {st.artifact['id']}](/atlas/artifact/{sid}/{st.artifact['id']})")
        if st.text:
            out.append(st.text)
    return "\n\n".join(out)


def atlas_object(res, eng: Engine) -> dict:
    steps = res.steps
    return {"session_id": res.session_id, "plan": res.plan, "planner": res.planner,
            "route": steps[-1].route if steps else None, "model": steps[-1].model if steps else None,
            "timings": {"route_ms": round(res.plan_ms, 1),
                        "load_ms": round(1000 * sum(s.load_s for s in steps)),
                        "swap_ms": round(1000 * sum(s.load_s + s.waited_preload_s for s in steps)),
                        "ttft_ms": round(1000 * steps[0].first_output_s) if steps and steps[0].first_output_s else None,
                        "total_ms": round(1000 * res.total_s)},
            "evicted": [e for s in steps for e in s.evicted], "prefetched": [p for s in steps for p in s.prefetched],
            "peak_rss_gb": res.peak_rss_gb, "artifacts": [s.artifact for s in steps if s.artifact],
            "steps": [asdict(s) for s in steps], "resident": res.resident_after}


def _decode_data_urls(atts: list[dict], tmp: Path) -> list[dict]:
    """atlas.attachments [{kind, name, data_url}] (browser page) -> files."""
    out = []
    for a in atts or []:
        m = re.match(r"data:([\w/+.-]+)?(;base64)?,(.*)", a.get("data_url") or "", re.S)
        if not m or a.get("kind") not in ("image", "audio"):
            continue
        ext = Path(a.get("name") or "").suffix or "." + ((m.group(1) or "").split("/")[-1] or "bin")
        f = tmp / f"up_{uuid.uuid4().hex[:8]}{ext[:6]}"
        f.write_bytes(base64.b64decode(m.group(3)) if m.group(2) else m.group(3).encode())
        out.append({"kind": a["kind"], "path": str(f)})
    return out


def make_handler(eng: Engine, origins: set[str], tmp: Path, static: Path | None = None):
    lock = threading.Lock()       # one turn at a time: models share one memory budget

    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, fmt, *a):
            pass

        # ------------------------------------------------ plumbing
        def _cors(self):
            o = self.headers.get("Origin")
            if o and (o in origins or LOCAL_ORIGIN.match(o)):
                self.send_header("Access-Control-Allow-Origin", o)
                self.send_header("Vary", "Origin")
                self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
                self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
                self.send_header("Access-Control-Allow-Private-Network", "true")

        def _json(self, code: int, obj) -> None:
            b = json.dumps(obj, default=str).encode()
            self.send_response(code)
            self._cors()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def _body(self) -> dict:
            n = int(self.headers.get("Content-Length", 0))
            return json.loads(self.rfile.read(n) or b"{}")

        def do_OPTIONS(self):
            self.send_response(204)
            self._cors()
            self.send_header("Content-Length", "0")
            self.end_headers()

        # ------------------------------------------------ GET
        def do_GET(self):
            path = urlparse(self.path).path
            if path == "/atlas/status":
                sl = eng.slots
                return self._json(200, {
                    "resident": [{"key": k, "name": eng.kit.models[k].name, "mem_gb": s.mem_gb, "pinned": k in sl.pinned,
                                  "last_used_s_ago": round(sl.clock() - s.last_used, 1)} for k, s in sl.slots.items()],
                    "budget_gb": eng.kit.budget_gb, "usable_gb": round(eng.kit.usable_gb, 2),
                    "used_gb": round(sl.used_gb, 2), "policy": sl.policy, "prefetch": sl.prefetch,
                    "memory": eng.memory, "planner": getattr(eng.planner, "name", "?"), "kit": eng.kit.version})
            if path == "/atlas/catalog":
                return self._json(200, {"routes": {r: [{"entry": e, "stages": [
                    {"key": m.key, "name": m.name, "mem_gb": m.mem_gb, "load_cold_s": m.load_cold_s,
                     "load_warm_s": m.load_warm_s, "license": m.license, "measured": m.measured}
                    for m in eng.kit.stages(e)]} for e in c] for r, c in eng.kit.routes.items()},
                    "input_kind": INPUT_KIND})
            m = re.fullmatch(r"/atlas/session/([\w.-]+)", path)
            if m:
                return self._json(200, eng.store.get(m.group(1)).to_dict())
            m = re.fullmatch(r"/atlas/artifact/([\w.-]+)/(a\d+)", path)
            if m:
                a = eng.store.get(m.group(1)).artifact(m.group(2))
                if not a:
                    return self._json(404, {"error": "no such artifact"})
                f = eng.store.dir(m.group(1)) / a.ref
                b = f.read_bytes()
                self.send_response(200)
                self._cors()
                self.send_header("Content-Type", mimetypes.guess_type(f.name)[0] or "application/octet-stream")
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)
                return None
            if path == "/health" or (path == "/" and not static):
                return self._json(200, {"ok": True})
            if static is not None:
                return self._static(path)
            return self._json(404, {"error": "not found"})

        def _static(self, path: str):
            rel = path.lstrip("/") or "index.html"
            f = (static / rel).resolve()
            if f.is_dir():
                f = f / "index.html"
            if static.resolve() not in f.parents and f != static.resolve() or not f.is_file():
                return self._json(404, {"error": "not found"})
            b = f.read_bytes()
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", mimetypes.guess_type(f.name)[0] or "application/octet-stream")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
            return None

        # ------------------------------------------------ POST
        def do_POST(self):
            path = urlparse(self.path).path
            try:
                body = self._body()
            except json.JSONDecodeError:
                return self._json(400, {"error": "bad json"})
            m = re.fullmatch(r"/atlas/session/([\w.-]+)", path)
            if m:
                body["session_id"] = m.group(1)
                return self._json(200, eng.store.put(body).to_dict())
            if path == "/atlas/route":
                text = body.get("text", "")
                kinds = body.get("attachments", [])
                s = eng.store.get(body["session_id"]) if body.get("session_id") else None
                plan = eng.planner.plan(text, kinds, s)
                steps = []
                for st in plan.steps:
                    entry, keys = eng.pick(st.route)
                    steps.append({**asdict(st), "model": entry, "resident": bool(keys) and all(k in eng.slots.slots for k in keys),
                                  "est_load_s": sum(eng.kit.models[k].load_cold_s for k in keys if k not in eng.slots.slots)})
                return self._json(200, {"plan": steps, "facts": plan.facts, "planner": plan.planner,
                                        "route_ms": round(plan.latency_ms, 2)})
            if path == "/v1/chat/completions":
                return self._chat(body)
            return self._json(404, {"error": "not found"})

        def _chat(self, body: dict):
            msgs = body.get("messages") or []
            last = next((m for m in reversed(msgs) if m.get("role") == "user"), None)
            if not last:
                return self._json(400, {"error": "no user message"})
            text, atts = _decode_parts(last.get("content"), tmp)
            ext = body.get("atlas") or {}
            atts += _decode_data_urls(ext.get("attachments"), tmp)
            sid = ext.get("session_id") or body.get("session_id") or eng.store.new().session_id
            model = body.get("model") or "auto"
            force = None if model == "auto" else model
            if force and force not in eng.kit.models and force not in eng.kit.staged:
                return self._json(400, {"error": f"unknown model {force}"})
            cid = "chatcmpl-" + uuid.uuid4().hex[:12]
            if not body.get("stream"):
                with lock:
                    res = eng.turn(sid, text, atts, force_model=force)
                return self._json(200, {
                    "id": cid, "object": "chat.completion", "created": int(time.time()), "model": model,
                    "choices": [{"index": 0, "finish_reason": "stop",
                                 "message": {"role": "assistant", "content": _answer_text(res, sid)}}],
                    "atlas": atlas_object(res, eng)})
            # SSE: progress events as `atlas` chunks, then the content, then [DONE]
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "close")
            self.end_headers()

            def send(obj):
                self.wfile.write(b"data: " + json.dumps(obj, default=str).encode() + b"\n\n")
                self.wfile.flush()

            def chunk(delta=None, atlas=None, finish=None):
                c = {"id": cid, "object": "chat.completion.chunk", "created": int(time.time()), "model": model,
                     "choices": [{"index": 0, "delta": delta or {}, "finish_reason": finish}]}
                if atlas is not None:
                    c["atlas"] = atlas
                send(c)

            with lock:
                res = eng.turn(sid, text, atts, force_model=force, on_event=lambda ev: chunk(atlas={"event": ev}))
            chunk(delta={"role": "assistant", "content": _answer_text(res, sid)})
            chunk(atlas=atlas_object(res, eng), finish="stop")
            self.wfile.write(b"data: [DONE]\n\n")
            self.wfile.flush()
            self.close_connection = True
            return None

    return H


class _Server(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        if not isinstance(sys.exc_info()[1], (ConnectionError, TimeoutError)):     # a closed browser tab is not an error
            super().handle_error(request, client_address)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--host", default="127.0.0.1", help="bind address (keep it local)")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--profile", help="atlas-kit-profile/0.1 YAML (kit/profiles/*.yaml); default router/hotswap/kit.yaml")
    ap.add_argument("--models-dir", help="where model files are stored (default ~/.cache/atlas-router/models)")
    ap.add_argument("--static", help="serve this directory too (e.g. site/), so /demo/ is same-origin")
    ap.add_argument("--llama-server", help="path to the llama-server binary")
    ap.add_argument("--mock", action="store_true", help="fake workers with the kit's timings (no downloads)")
    ap.add_argument("--mock-speed", type=float, default=0.1, help="mock time scale (1 = the kit's real timings)")
    ap.add_argument("--policy", default="cost", choices=POLICIES[:-1])
    ap.add_argument("--prefetch", default="warm", choices=PREFETCH)
    ap.add_argument("--memory", default="packet", choices=STRATEGIES)
    ap.add_argument("--planner", default="rules", choices=["rules", "embed", "llm"])
    ap.add_argument("--budget-gb", type=float, default=None)
    ap.add_argument("--sessions", default=str(Path.home() / ".cache" / "atlas-hotswap" / "sessions"))
    ap.add_argument("--allow-origin", action="append", default=[], help="extra CORS origin (repeatable)")
    a = ap.parse_args(argv)
    import os
    if a.models_dir:
        os.environ["ROUTER_MODELS_DIR"] = str(Path(a.models_dir).expanduser())
    if a.llama_server:
        os.environ["LLAMA_SERVER"] = a.llama_server
    kit = None
    if a.profile:
        from .kit import load_profile
        try:
            kit = load_profile(a.profile, budget_gb=a.budget_gb, planner=a.planner)
        except ValueError as e:
            raise SystemExit(str(e)) from None
        skipped = getattr(kit, "skipped", [])
        print(f"profile {Path(a.profile).name}: {len(kit.routes)} tasks, {len(kit.models)} models"
              + (f" ({len(skipped)} left out: the kit cannot run them yet)" if skipped else ""), flush=True)
    eng = Engine.create(kit=kit, mode="mock" if a.mock else "real", policy=a.policy, prefetch=a.prefetch, memory=a.memory,
                        planner=a.planner, sessions_dir=a.sessions, budget_gb=a.budget_gb,
                        **({"speed": a.mock_speed} if a.mock else {}))
    tmp = Path(tempfile.mkdtemp(prefix="atlas-hotswap-"))
    static = Path(a.static).resolve() if a.static else None
    try:
        srv = _Server((a.host, a.port), make_handler(eng, set(a.allow_origin), tmp, static))
    except OSError as e:
        eng.close()
        raise SystemExit(f"Port {a.port} is already in use ({e.strerror}). Is the kit running in another window? "
                         "Stop it there, or choose another port: ATLAS_LOCAL_PORT=8766 ./kit/atlas-local up") from None
    print(f"atlas hot-swap engine on http://{a.host}:{a.port} ({'mock' if a.mock else 'real'} workers, "
          f"policy={a.policy}, prefetch={a.prefetch}, memory={a.memory}, planner={a.planner})", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        eng.close()


if __name__ == "__main__":
    main()
