"""One shard of the RAIL audio-understanding benchmark for a GGUF audio model served by llama-server.

RAIL (arXiv 2606.11260, https://github.com/AIMS-RAIL/RAIL, CC BY 4.0) is run with its authors' own code:
their item order, prompts, sharding, greedy decoding, 512-token cap and rule-based scoring. This file only
adds a model adapter that sends the same waveforms to a llama.cpp server instead of a transformers model.

  python rail/run.py --rail RAIL --server llama-bin/llama-server --model-id Qwen/Qwen2.5-Omni-7B \
      --repo ggml-org/Qwen2.5-Omni-7B-GGUF --file Qwen2.5-Omni-7B-Q8_0.gguf \
      --mmproj mmproj-Qwen2.5-Omni-7B-Q8_0.gguf --shard 0/12 --out runs/x [--limit-per-task N]

The scores are our own runs of a quantized file. They are not the benchmark authors' results, and the
paper's main table uses a paid LLM judge for four of the five capabilities, which is not used here.
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

DATASET = "AIMS-RAIL/RAIL"
SAMPLE_RATE = 16000


def retry(fn, tries: int = 7):
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001 - shared Hub token: 1000 requests per 5 min
            if k == tries - 1:
                raise
            print(f"retry after {type(e).__name__}: {str(e)[:160]}", flush=True)
            time.sleep(min(300, 20 * 2 ** k))


def wav_bytes(samples, rate: int = SAMPLE_RATE) -> bytes:
    """Mono float samples in [-1, 1] as a 16-bit WAV file."""
    import numpy as np

    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(samples, -1, 1) * 32767).round().astype("<i2").tobytes())
    return buf.getvalue()


def chat_body(clips: list[bytes], prompt: str, max_new_tokens: int) -> dict:
    """Clips first, in order, then the prompt, as in RAIL's generic chat adapter. Greedy decoding."""
    content = [{"type": "input_audio", "input_audio": {"data": base64.b64encode(c).decode(), "format": "wav"}}
               for c in clips]
    content.append({"type": "text", "text": prompt})
    return {"messages": [{"role": "user", "content": content}], "temperature": 0, "top_k": 1, "seed": 0,
            "max_tokens": max_new_tokens, "cache_prompt": False,
            "chat_template_kwargs": {"enable_thinking": False}}


class Server:
    def __init__(self, exe: str, args: list[str], log: Path, port: int = 8092):
        self.base, self.log = f"http://127.0.0.1:{port}", log
        # one core stays free: 7B shards that kept all four busy lost their runner (see mmau/run.py)
        cmd = ["nice", "-n", "10", exe, "--host", "127.0.0.1", "--port", str(port),
               "-t", str(max(1, (os.cpu_count() or 4) - 1)), *args]
        print("$", " ".join(cmd), flush=True)
        self.fh = open(log, "w")
        self.proc = subprocess.Popen(cmd, stdout=self.fh, stderr=subprocess.STDOUT)
        t0 = time.time()
        while True:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited with {self.proc.returncode}")
            try:
                with urllib.request.urlopen(self.base + "/health", timeout=5) as r:
                    if r.status == 200:
                        return
            except OSError:
                pass
            if time.time() - t0 > 1500:
                raise TimeoutError("llama-server did not become ready")
            time.sleep(3)

    def chat(self, body: dict) -> dict:
        req = urllib.request.Request(self.base + "/v1/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=3600) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"HTTP {e.code}: {e.read()[:300]!r}") from e

    def close(self) -> None:
        self.proc.terminate()
        try:
            self.proc.wait(30)
        except subprocess.TimeoutExpired:
            self.proc.kill()


def register_adapter(server: Server, info: dict) -> None:
    from rail_eval import models

    class LlamaServerLM(models.AudioLM):
        name = "llama_server"
        sampling_rate = SAMPLE_RATE
        max_clip_seconds = None

        def load(self) -> None:
            pass

        def describe(self) -> dict:
            return {"adapter": self.name, "model_class": "llama.cpp GGUF", "gpu": None,
                    "sampling_rate": SAMPLE_RATE, **info}

        def generate(self, audio_files, prompt, max_new_tokens):
            clips = [wav_bytes(models.load_audio(p, SAMPLE_RATE)) for p in audio_files]
            t0 = time.time()
            r = server.chat(chat_body(clips, prompt, max_new_tokens))
            c, u = r["choices"][0], r.get("usage") or {}
            return {"response": (c["message"].get("content") or "").strip(),
                    "n_input_tokens": u.get("prompt_tokens"), "n_output_tokens": u.get("completion_tokens"),
                    "hit_max_new_tokens": c.get("finish_reason") == "length",
                    "gen_seconds": round(time.time() - t0, 3), "n_clips_truncated": 0}

    models.ADAPTERS["llama_server"] = LlamaServerLM


def main() -> int:
    ap = argparse.ArgumentParser()
    for name in ("rail", "server", "model-id", "repo", "file", "mmproj", "out"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit-per-task", type=int, default=0)
    ap.add_argument("--ctx", type=int, default=16384)
    a = ap.parse_args()

    from huggingface_hub import HfApi, hf_hub_download, snapshot_download

    root = Path(a.rail).resolve()
    sys.path.insert(0, str(root / "eval"))
    import run_rail_eval
    from rail_eval.data import load_items

    k, n = map(int, a.shard.split("/"))
    items = load_items(str(root), limit_per_task=a.limit_per_task, seed=0)[k::n]
    clips = sorted({p for it in items for p in it["audio_paths"]})
    data_sha = retry(lambda: HfApi().dataset_info(DATASET)).sha
    retry(lambda: snapshot_download(DATASET, repo_type="dataset", revision=data_sha, local_dir=root,
                                    allow_patterns=clips, max_workers=4))
    # Git LFS pointers are ~130 bytes; a clip that is still one would be scored as a wrong answer
    bad = [p for p in clips if not (root / p).exists() or (root / p).stat().st_size < 1000]
    if bad:
        raise SystemExit(f"{len(bad)} of {len(clips)} clips missing, e.g. {bad[:3]}")
    sha = retry(lambda: HfApi().model_info(a.repo)).sha
    model = retry(lambda: hf_hub_download(a.repo, a.file, revision=sha))
    # "<repo>::<file>" names a projector kept in another repo (some repos ship one without the audio part)
    mm_repo, _, mm_file = a.mmproj.rpartition("::")
    mmproj = retry(lambda: hf_hub_download(mm_repo or a.repo, mm_file, revision=None if mm_repo else sha))

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    server = Server(a.server, ["-m", model, "--mmproj", mmproj, "--no-mmproj-offload", "-c", str(a.ctx), "-np", "1",
                               "--cache-ram", "0", "--jinja", "--reasoning", "off"], out / "server.log")
    info = {"model_id": a.model_id, "repo": a.repo, "file": a.file, "mmproj": a.mmproj, "revision": sha,
            "file_bytes": os.path.getsize(model), "mmproj_bytes": os.path.getsize(mmproj),
            "dataset_revision": data_sha, "rail_ref": os.environ.get("RAIL_REF", ""),
            "llama_ref": os.environ.get("LLAMA_REF", ""), "run_url": os.environ.get("RUN_URL", "")}
    register_adapter(server, info)
    with urllib.request.urlopen(server.base + "/props", timeout=60) as r:
        if not json.loads(r.read()).get("modalities", {}).get("audio"):
            server.close()
            raise SystemExit("this model and projector pair takes no audio input")
    sys.argv = ["run_rail_eval.py", "infer", "--out", str(out), "--data", str(root), "--model", a.model_id,
                "--model-name", f"{a.model_id} ({a.file})", "--adapter", "llama_server",
                "--num-shards", str(n), "--shard-index", str(k), "--log-every", "10",
                "--limit-per-task", str(a.limit_per_task)]
    try:
        run_rail_eval.main()
        run_rail_eval.main()  # resumes: only items that ended in an error are asked again
    finally:
        server.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
