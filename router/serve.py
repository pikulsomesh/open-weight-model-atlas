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


def resolve_gguf(gguf: dict, token: str | None = None) -> Path:
    """Download the GGUF for a catalog entry (first repo that has a matching quant)."""
    from huggingface_hub import HfApi, hf_hub_download

    api = HfApi(token=token)
    pat = re.compile(re.escape(gguf["quant"]), re.I)
    errors = []
    for repo in gguf["repos"]:
        try:
            files = sorted(f for f in api.list_repo_files(repo) if f.endswith(".gguf") and pat.search(f))
        except Exception as e:  # repo missing or gated
            errors.append(f"{repo}: {e.__class__.__name__}")
            continue
        if not files:
            errors.append(f"{repo}: no {gguf['quant']} file")
            continue
        # Split GGUFs (-00001-of-0000N) must all be downloaded; llama.cpp loads part 1.
        paths = [Path(hf_hub_download(repo, f, local_dir=MODELS_DIR / repo, token=token)) for f in files]
        return paths[0]
    raise FileNotFoundError("; ".join(errors))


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
        self.proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        while time.perf_counter() - t0 < timeout:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited: {self.proc.stderr.read()[-2000:]}")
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

    def chat(self, messages: list[dict], max_tokens: int = 512, stream: bool = True, **kw) -> dict:
        """Greedy chat completion. Returns text, ttft_s, total_s, n_tokens, server timings."""
        body = {"messages": messages, "max_tokens": max_tokens, "temperature": 0, "stream": stream,
                "cache_prompt": False, **kw}
        t0 = time.perf_counter()
        if not stream:
            r = requests.post(self.url + "/v1/chat/completions", json=body, timeout=3600).json()
            return {"text": r["choices"][0]["message"]["content"], "ttft_s": None,
                    "total_s": time.perf_counter() - t0, "n_tokens": r.get("usage", {}).get("completion_tokens"),
                    "timings": r.get("timings")}
        ttft, parts, timings, n = None, [], None, 0
        with requests.post(self.url + "/v1/chat/completions", json=body, stream=True, timeout=3600) as r:
            for line in r.iter_lines():
                if not line or not line.startswith(b"data: ") or line == b"data: [DONE]":
                    continue
                ev = json.loads(line[6:])
                timings = ev.get("timings", timings)
                for ch in ev.get("choices", []):
                    delta = (ch.get("delta") or {}).get("content")
                    if delta:
                        if ttft is None:
                            ttft = time.perf_counter() - t0
                        parts.append(delta)
                        n += 1
        return {"text": "".join(parts), "ttft_s": ttft, "total_s": time.perf_counter() - t0,
                "n_tokens": n, "timings": timings}

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.proc = None

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *a):
        self.stop()
