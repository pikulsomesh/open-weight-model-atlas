"""Python model worker (diffusers image/video, Kokoro TTS) in its own process.

Parent side: PyWorker starts `python -m router.hotswap.workers.py --kind ... --port N`, waits for
/health, posts /run, and terminates the process to unload (all of its memory returns to the OS).
Child side: `serve()` loads the model, then answers /run with a JSON request.

Kinds:
  tts_kitten      {text, out.wav}                       -> wav
  tts_kokoro      {text, out.wav}                       -> wav (24 kHz)
  t2i_diffusers   {prompt, out.png, seed}               -> png
  video_encode    {prompt, out.pt}                      -> prompt embeddings (stage 1 of LTX-Video)
  video_generate  {embeds.pt, image?, out.gif, seed}    -> animated GIF + frames .npy (stage 2)
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from ..errors import check_disk, check_extra
from ..kit import ModelSpec


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def cpu_has_fast_bf16() -> bool:
    """AVX-512 BF16 or AMX: BF16 matmuls run at full speed. Without them (e.g. EPYC 7763) BF16 on
    CPU is ~100x slower (atlas video speed run 47815839400), so the denoiser must run in FP32."""
    try:
        flags = Path("/proc/cpuinfo").read_text()
    except OSError:
        return False
    return any(f in flags for f in ("avx512_bf16", "amx_bf16", "amx_tile"))


# ============================================================ parent side
class PyWorker:
    def __init__(self, spec: ModelSpec, threads: int | None = None, log_dir: str | None = None, **_):
        self.spec, self.threads = spec, threads or os.cpu_count()
        self.proc = None
        self.port = None
        self.log_dir = Path(log_dir or os.environ.get("RUNNER_TEMP", "/tmp"))
        self.was_warm = None

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    @property
    def hf(self) -> str:
        """Model repo id, or a local prepared copy (ROUTER_HF_OVERRIDES = JSON {repo: dir})."""
        return json.loads(os.environ.get("ROUTER_HF_OVERRIDES") or "{}").get(self.spec.hf, self.spec.hf)

    def files(self) -> list[str]:
        from huggingface_hub import snapshot_download
        if Path(self.hf).is_dir():
            return [str(p) for p in Path(self.hf).rglob("*") if p.suffix in (".safetensors", ".bin")]
        try:
            d = Path(snapshot_download(self.spec.hf, local_files_only=True, allow_patterns=_patterns(self.spec.kind)))
        except Exception:  # noqa: BLE001 - not downloaded yet
            return []
        return [str(p) for p in d.rglob("*") if p.is_file() and p.suffix in (".safetensors", ".bin", ".pth", ".pt")]

    def download(self) -> None:
        from huggingface_hub import snapshot_download
        if not self.files():
            check_disk(Path.home(), float(self.spec.opts.get("disk_gb") or 0), self.spec.name)
        if not Path(self.hf).is_dir():
            snapshot_download(self.hf, allow_patterns=_patterns(self.spec.kind))

    def start(self, timeout: float = 3600) -> float:
        import requests

        check_extra(self.spec)
        if self.spec.extra:                       # kit: a missing file or a lost connection is reported plainly
            self.download()
        self.port = _free_port()
        cmd = [sys.executable, "-m", "router.hotswap.workers.py", "--kind", self.spec.kind, "--hf", self.hf,
               "--opts", json.dumps(self.spec.opts), "--port", str(self.port), "--threads", str(self.threads)]
        self.log_path = self.log_dir / f"pyworker-{self.spec.key}-{self.port}.log"
        self._log = open(self.log_path, "w")
        t0 = time.perf_counter()
        self.proc = subprocess.Popen(cmd, stdout=self._log, stderr=subprocess.STDOUT)
        while time.perf_counter() - t0 < timeout:
            if self.proc.poll() is not None:
                raise RuntimeError(f"{self.spec.key} worker exited: {self.log_path.read_text()[-3000:]}")
            try:
                r = requests.get(self.url + "/health", timeout=1)
                if r.status_code == 200:
                    return r.json().get("load_s", time.perf_counter() - t0)
            except requests.RequestException:
                pass
            time.sleep(0.1)
        self.stop()
        raise TimeoutError(f"{self.spec.key} worker did not become ready")

    def run(self, req: dict) -> dict:
        import requests

        t0 = time.perf_counter()
        r = requests.post(self.url + "/run", json=req, timeout=float(os.environ.get("HOTSWAP_STEP_TIMEOUT", 1800)))
        if r.status_code != 200:
            raise RuntimeError(f"{self.spec.key}: {r.text[-1500:]}")
        out = r.json()
        out.setdefault("run_s", time.perf_counter() - t0)
        return out

    def stop(self) -> None:
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(20)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(10)
        self.proc = None
        if getattr(self, "_log", None):
            self._log.close()
            self._log = None

    def rss_gb(self) -> float | None:
        import psutil
        try:
            p = psutil.Process(self.proc.pid)
            return sum(x.memory_info().rss for x in [p] + p.children(recursive=True)) / 1e9
        except Exception:  # noqa: BLE001
            return None


def _patterns(kind: str | None) -> list[str] | None:
    """Download only what a stage needs (the LTX repo also holds single-file checkpoints)."""
    if kind == "video_encode":
        return ["model_index.json", "text_encoder/*", "tokenizer/*", "scheduler/*"]
    if kind == "video_generate":
        return ["model_index.json", "transformer/*", "vae/*", "scheduler/*"]
    if kind == "t2i_diffusers":
        return ["model_index.json", "*/config.json", "*/*.json", "*/*.txt", "*/diffusion_pytorch_model.safetensors",
                "*/model.safetensors", "*/vocab*", "*/merges*", "*/spiece*"]
    return None


# ============================================================ child side
class Model:
    def __init__(self, kind: str, hf: str, opts: dict):
        self.kind, self.hf, self.opts = kind, hf, opts
        getattr(self, f"_load_{kind}")()

    # ---------------- Kokoro TTS
    def _load_tts_kokoro(self):
        from kokoro import KPipeline
        self.p = KPipeline(lang_code="a", repo_id=self.hf)
        self.voice = self.opts.get("voice", "af_heart")

    def _run_tts_kokoro(self, req):
        import numpy as np
        import soundfile as sf
        chunks = [np.asarray(r.audio if hasattr(r, "audio") else r[2], dtype="float32")
                  for r in self.p(req["text"][:4000], voice=self.voice)]
        x = np.concatenate(chunks) if chunks else np.zeros(2400, dtype="float32")
        sf.write(req["out"], x, 24000)
        return {"path": req["out"], "audio_s": len(x) / 24000}

    # ---------------- KittenTTS
    def _load_tts_kitten(self):
        from kittenml import KittenTTS
        self.p = KittenTTS(self.hf)
        self.sr = int(getattr(self.p, "sample_rate", 24000))

    def _run_tts_kitten(self, req):
        import numpy as np
        import soundfile as sf
        kw = {"voice": self.opts["voice"]} if self.opts.get("voice") else {}
        x = self.p.generate(req["text"][:4000], **kw)
        x = np.asarray(x.detach().cpu() if hasattr(x, "detach") else x, dtype="float32").reshape(-1)
        sf.write(req["out"], x, self.sr)
        return {"path": req["out"], "audio_s": len(x) / self.sr}

    # ---------------- text-to-image
    def _load_t2i_diffusers(self):
        import torch
        from diffusers import AutoPipelineForText2Image
        self.torch = torch
        self.p = AutoPipelineForText2Image.from_pretrained(self.hf, torch_dtype=torch.float32)
        self.p.set_progress_bar_config(disable=True)
        if getattr(self.p, "safety_checker", None) is not None:
            self.p.safety_checker = None

    def _run_t2i_diffusers(self, req):
        o = self.opts
        img = self.p(req["prompt"][:600], num_inference_steps=int(o.get("steps", 2)),
                     guidance_scale=float(o.get("guidance", 0.0)), height=int(o.get("size", 512)),
                     width=int(o.get("size", 512)),
                     generator=self.torch.Generator().manual_seed(int(req.get("seed", 0)))).images[0]
        img.save(req["out"])
        return {"path": req["out"]}

    # ---------------- LTX-Video stage 1: text encoder only
    def _load_video_encode(self):
        import torch
        from diffusers import DiffusionPipeline
        self.torch = torch
        self.p = DiffusionPipeline.from_pretrained(self.hf, torch_dtype=torch.bfloat16, transformer=None, vae=None)

    def _run_video_encode(self, req):
        with self.torch.no_grad():
            out = self.p.encode_prompt(prompt=req["prompt"][:600], negative_prompt=req.get("negative", ""),
                                       do_classifier_free_guidance=True, num_videos_per_prompt=1,
                                       device=self.torch.device("cpu"))
        names = ["prompt_embeds", "prompt_attention_mask", "negative_prompt_embeds", "negative_prompt_attention_mask"]
        self.torch.save({n: o for n, o in zip(names, out)}, req["out"])
        return {"path": req["out"]}

    # ---------------- LTX-Video stage 2: denoiser + VAE
    def _load_video_generate(self):
        import torch
        from diffusers import LTXImageToVideoPipeline, LTXPipeline
        self.torch = torch
        self.dtype = torch.bfloat16 if cpu_has_fast_bf16() else torch.float32
        kw = dict(torch_dtype=self.dtype, text_encoder=None, tokenizer=None)
        self.i2v = LTXImageToVideoPipeline.from_pretrained(self.hf, **kw)
        # the text-to-video pipeline shares every module with the image-to-video one
        self.t2v = LTXPipeline(**{k: v for k, v in self.i2v.components.items() if k in
                                  ("scheduler", "vae", "text_encoder", "tokenizer", "transformer")})
        for p in (self.i2v, self.t2v):
            p.set_progress_bar_config(disable=True)
        print(f"video denoiser dtype {self.dtype}", flush=True)

    def _run_video_generate(self, req):
        import numpy as np
        from PIL import Image
        o = self.opts
        emb = self.torch.load(req["embeds"])
        emb = {k: (v.to(self.dtype) if v.is_floating_point() else v) for k, v in emb.items()}
        kw = dict(height=int(o.get("height", 256)), width=int(o.get("width", 256)),
                  num_frames=int(o.get("frames", 17)), num_inference_steps=int(o.get("steps", 4)),
                  generator=self.torch.Generator().manual_seed(int(req.get("seed", 0))), output_type="np", **emb)
        if req.get("image"):
            img = Image.open(req["image"]).convert("RGB").resize((kw["width"], kw["height"]))
            frames = self.i2v(image=img, **kw).frames[0]
        else:
            frames = self.t2v(**kw).frames[0]
        frames = (np.clip(np.asarray(frames), 0, 1) * 255).astype("uint8")
        np.save(Path(req["out"]).with_suffix(".npy"), frames)
        ims = [Image.fromarray(f) for f in frames]
        ims[0].save(req["out"], save_all=True, append_images=ims[1:], duration=int(1000 / o.get("fps", 8)), loop=0)
        return {"path": req["out"], "frames": len(ims), "dtype": str(self.dtype)}

    def run(self, req):
        return getattr(self, f"_run_{self.kind}")(req)


def serve(kind: str, hf: str, opts: dict, port: int, threads: int) -> None:
    import threading
    try:
        import torch
        torch.set_num_threads(threads)
    except ImportError:
        pass
    t0 = time.perf_counter()
    model = Model(kind, hf, opts)
    load_s = time.perf_counter() - t0
    lock = threading.Lock()

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, obj):
            b = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            self._send(200, {"ok": True, "load_s": load_s, "kind": kind})

        def do_POST(self):
            req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            try:
                with lock:
                    t = time.perf_counter()
                    out = model.run(req)
                    out["run_s"] = time.perf_counter() - t
                self._send(200, out)
            except Exception as e:  # noqa: BLE001
                import traceback
                traceback.print_exc()
                self._send(500, {"error": f"{type(e).__name__}: {e}"})

    print(f"{kind} {hf} loaded in {load_s:.1f} s; serving on {port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True)
    ap.add_argument("--hf", required=True)
    ap.add_argument("--opts", default="{}")
    ap.add_argument("--port", type=int, required=True)
    ap.add_argument("--threads", type=int, default=os.cpu_count())
    a = ap.parse_args()
    serve(a.kind, a.hf, json.loads(a.opts), a.port, a.threads)
