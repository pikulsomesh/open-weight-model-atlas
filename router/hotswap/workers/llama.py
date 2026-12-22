"""llama.cpp worker (text, vision and speech-in models): one llama-server process per model."""
from __future__ import annotations

import base64
import io
import json
import os
import time
from pathlib import Path

from ..errors import check_disk
from ..kit import ModelSpec


def _data_url(path: str) -> str:
    ext = Path(path).suffix.lower().lstrip(".") or "png"
    mime = {"jpg": "jpeg"}.get(ext, ext)
    return f"data:image/{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def _wav16k_b64(path: str) -> str:
    import numpy as np
    import soundfile as sf

    x, sr = sf.read(path, dtype="float32", always_2d=False)
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != 16000:
        n = int(len(x) * 16000 / sr)
        x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype("float32")
    buf = io.BytesIO()
    sf.write(buf, x, 16000, format="WAV", subtype="PCM_16")
    return base64.b64encode(buf.getvalue()).decode()


def _read_json(p: Path) -> dict:
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return {}


class LlamaWorker:
    def __init__(self, spec: ModelSpec, threads: int | None = None, token: str | None = None, **_):
        self.spec, self.threads = spec, threads or os.cpu_count()
        self.token = token or os.environ.get("HF_TOKEN")
        self.srv = None
        self._paths: list[str] = []
        self.was_warm = None

    def resolve(self) -> tuple[Path, list[str]]:
        """GGUF (+ projector) path. Files found once are kept in <models dir>/resolved.json (also
        written by bench/hotswap/fetch_models.py), so later starts need no internet connection."""
        from router.serve import MODELS_DIR, resolve_gguf, server_args

        m = MODELS_DIR / "resolved.json"
        known = _read_json(m)
        hit = known.get(self.spec.key)
        if hit and all(Path(f).exists() for f in (hit["model"], hit.get("mmproj")) if f):
            path = Path(hit["model"])
            extra = ["--mmproj", hit["mmproj"]] if hit.get("mmproj") else []
        else:
            if not (MODELS_DIR / self.spec.gguf["repos"][0]).exists():
                check_disk(MODELS_DIR, float(self.spec.opts.get("disk_gb") or 0), self.spec.name)
            path = resolve_gguf(self.spec.gguf, self.token)
            extra = server_args(self.spec.gguf, self.token)
            entry = {"model": str(Path(path).resolve()), "mmproj": str(Path(extra[1]).resolve()) if extra else None}
            tmp = m.with_suffix(f".{os.getpid()}.tmp")
            tmp.write_text(json.dumps({**_read_json(m), self.spec.key: entry}, indent=1))
            tmp.replace(m)
        self._paths = [str(path)] + [extra[1]] if extra else [str(path)]
        return path, extra

    def download(self) -> None:
        self.resolve()

    def files(self) -> list[str]:
        if not self._paths:
            self.resolve()
        return self._paths

    def start(self) -> float:
        from router.serve import LlamaServer

        path, extra = self.resolve()             # downloads on first use (not timed as load)
        self.srv = LlamaServer(path, ctx=self.spec.ctx, threads=self.threads, extra=extra + self.spec.extra_args)
        return self.srv.start()

    def chat(self, messages: list[dict], max_tokens: int = 512, stream: bool = False, **kw) -> dict:
        return self.srv.chat(messages, max_tokens=max_tokens, stream=stream, **kw)

    def run(self, req: dict) -> dict:
        """req: {messages, max_tokens, image?: path, audio?: path}. Media are attached to the
        last user message (OpenAI content parts, as llama-server's multimodal API expects)."""
        msgs = [dict(m) for m in req["messages"]]
        parts = []
        if req.get("image"):
            parts.append({"type": "image_url", "image_url": {"url": _data_url(req["image"])}})
        if req.get("audio"):
            parts.append({"type": "input_audio", "input_audio": {"data": _wav16k_b64(req["audio"]), "format": "wav"}})
        if parts:
            msgs[-1] = {"role": "user", "content": parts + [{"type": "text", "text": msgs[-1]["content"]}]}
        t0 = time.perf_counter()
        kw = dict(max_tokens=req.get("max_tokens", 384), stream=req.get("stream", True),
                  timeout=float(os.environ.get("HOTSWAP_STEP_TIMEOUT", 1800)))
        if "think" in req:
            kw["chat_template_kwargs"] = {"enable_thinking": bool(req["think"])}
        # Thinking helps with maths, but a small computer can spend 15 minutes on it. After the limit,
        # or when thinking used every token, ask for the answer directly, with the working so far.
        limit = {"first_text_s": float(os.environ.get("HOTSWAP_THINK_S", 300))} if req.get("think") and kw["stream"] else {}
        note = None
        out = self.srv.chat(msgs, **kw, **limit)
        if not (out["text"] or "").strip() and req.get("think"):
            notes = (out.get("thinking") or "")[-4000:].strip()
            took = time.perf_counter() - t0
            note = f"Thinking was stopped after {took / 60:.0f} minutes to answer sooner, so check this result."
            print(f"[think] stopped after {took:.0f} s with {len(out.get('thinking') or '')} characters of working", flush=True)
            if notes and isinstance(msgs[-1]["content"], str):
                msgs[-1] = {**msgs[-1], "content": f"{msgs[-1]['content']}\n\nWorking so far (may be cut off):\n{notes}\n\n"
                                                   "Use this working to give the final answer."}
            out = self.srv.chat(msgs, **{**kw, "chat_template_kwargs": {"enable_thinking": False}, "max_tokens": 1024})
        return {"text": out["text"], "ttft_s": out.get("ttft_s"), "run_s": time.perf_counter() - t0,
                "n_tokens": out.get("n_tokens"), "note": note}

    def stop(self) -> None:
        if self.srv:
            self.srv.stop()
            self.srv = None

    def rss_gb(self) -> float | None:
        return self.srv.rss_gb() if self.srv else None
