"""Load-on-demand llama.cpp server: start a model, query it, stop it.

This is the same pattern llama-swap and Ollama (keep_alive=0) implement: one model
process at a time, started when a request needs it and stopped afterwards.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import time
from pathlib import Path

import psutil
import requests

MODELS_DIR = Path(os.environ.get("ROUTER_MODELS_DIR", Path.home() / ".cache" / "atlas-router" / "models"))


def _pick(api, repos, quants, want_mmproj: bool):
    quants = [quants] if isinstance(quants, str) else list(quants)
    errors = []
    for repo in repos:
        try:
            files = [f for f in api.list_repo_files(repo) if f.endswith(".gguf")]
        except Exception as e:  # repo missing or gated
            errors.append(f"{repo}: {e.__class__.__name__}")
            continue
        if want_mmproj:
            mm = sorted((f for f in files if "mmproj" in f.lower()),
                        key=lambda f: (0 if re.search("f16", f, re.I) else 1 if re.search("q8", f, re.I) else 2, f))
            if mm:
                return repo, mm[:1]
            errors.append(f"{repo}: no mmproj")
            continue
        for q in quants:
            pat = re.compile(re.escape(q), re.I)
            hit = sorted(f for f in files if pat.search(f) and "mmproj" not in f.lower())
            if hit:
                return repo, hit
        errors.append(f"{repo}: none of {quants}")
    raise FileNotFoundError("; ".join(errors))


def resolve_gguf(gguf: dict, token: str | None = None, mmproj: bool = False) -> Path:
    """Download the GGUF (or its multimodal projector) for a catalog entry.

    gguf: {repos: [...], quant: "q4_k_m" | [preferred, fallback...], mmproj: bool}
    The first repo with a matching file wins. Split GGUFs (-00001-of-0000N) are all
    downloaded; llama.cpp loads part 1.
    """
    from huggingface_hub import HfApi, hf_hub_download

    quant = gguf["quant"] if isinstance(gguf["quant"], list) else [gguf["quant"]]
    if not mmproj and len(quant) == 1 and quant[0].endswith(".gguf") and "-of-" not in quant[0]:
        repo, files = gguf["repos"][0], quant          # exact file: no need to list the repository (that call is rate limited)
    else:
        repo, files = _pick(HfApi(token=token), gguf["repos"], gguf["quant"], mmproj)
    paths = [Path(hf_hub_download(repo, f, local_dir=MODELS_DIR / repo, token=token)) for f in files]
    return paths[0]


def server_args(gguf: dict, token: str | None = None) -> list[str]:
    """Extra llama-server args for a catalog entry (the projector for multimodal models)."""
    return ["--mmproj", str(resolve_gguf(gguf, token, mmproj=True))] if gguf.get("mmproj") else []


def find_server() -> str:
    exe = os.environ.get("LLAMA_SERVER") or shutil.which("llama-server")
    if not exe:
        raise FileNotFoundError("llama-server not found (set LLAMA_SERVER)")
    return exe


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class LlamaServer:
    def __init__(self, model_path: Path, ctx: int = 4096, threads: int | None = None, extra: list | None = None):
        self.model_path, self.ctx = Path(model_path), ctx
        self.threads = threads or os.cpu_count()
        self.extra = extra or []
        self.proc = None
        self.port = None
        self.load_s = None

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    def start(self, timeout: float = 600) -> float:
        self.port = _free_port()
        cmd = [find_server(), "-m", str(self.model_path), "-c", str(self.ctx), "-t", str(self.threads),
               "--host", "127.0.0.1", "--port", str(self.port), "--jinja", "-np", "1", *self.extra]
        t0 = time.perf_counter()
        # Server logs go to a file: an unread stderr pipe fills after ~64 KB of per-request
        # logging and then blocks the server (seen as hangs after ~100 requests).
        self.log_path = Path(os.environ.get("RUNNER_TEMP", "/tmp")) / f"llama-server-{self.port}.log"
        self._log = open(self.log_path, "w")
        self.proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=self._log, text=True)
        while time.perf_counter() - t0 < timeout:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited: {self.log_path.read_text()[-2000:]}")
            try:
                if requests.get(self.url + "/health", timeout=1).status_code == 200:
                    self.load_s = time.perf_counter() - t0
                    return self.load_s
            except requests.RequestException:
                pass
            time.sleep(0.05)
        self.stop()
        raise TimeoutError("llama-server did not become ready")

    def rss_gb(self) -> float | None:
        try:
            return psutil.Process(self.proc.pid).memory_info().rss / 1e9
        except Exception:
            return None

    def chat(self, messages: list[dict], max_tokens: int = 512, stream: bool = True, timeout: float = 3600,
             first_text_s: float | None = None, **kw) -> dict:
        """Greedy chat completion. Returns text, ttft_s, total_s, n_tokens, server timings.
        first_text_s (streaming only): give up, with empty text, when a thinking model has written
        no answer text after this many seconds. "thinking" holds what it thought (streaming only)."""
        body = {"messages": messages, "max_tokens": max_tokens, "temperature": 0, "stream": stream,
                "cache_prompt": False, **kw}
        t0 = time.perf_counter()
        if not stream:
            r = requests.post(self.url + "/v1/chat/completions", json=body, timeout=timeout).json()
            return {"text": r["choices"][0]["message"]["content"], "ttft_s": None,
                    "total_s": time.perf_counter() - t0, "n_tokens": r.get("usage", {}).get("completion_tokens"),
                    "timings": r.get("timings")}
        ttft, parts, thought, timings, n = None, [], [], None, 0
        with requests.post(self.url + "/v1/chat/completions", json=body, stream=True, timeout=timeout) as r:
            for line in r.iter_lines():
                if not line or not line.startswith(b"data: ") or line == b"data: [DONE]":
                    continue
                if first_text_s and ttft is None and time.perf_counter() - t0 > first_text_s:
                    break
                ev = json.loads(line[6:])
                timings = ev.get("timings", timings)
                for ch in ev.get("choices", []):
                    delta = (ch.get("delta") or {}).get("content")
                    thought.append((ch.get("delta") or {}).get("reasoning_content") or "")
                    if delta:
                        if ttft is None:
                            ttft = time.perf_counter() - t0
                        parts.append(delta)
                        n += 1
        return {"text": "".join(parts), "ttft_s": ttft, "total_s": time.perf_counter() - t0,
                "n_tokens": n, "timings": timings, "thinking": "".join(thought)}

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.proc = None
        if getattr(self, "_log", None):
            self._log.close()
            self._log = None

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *a):
        self.stop()
