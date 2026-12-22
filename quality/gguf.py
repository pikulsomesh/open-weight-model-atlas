"""Quantized-file backends of the quality harness: llama.cpp's llama-server (reranking, speech
recognition) and stable-diffusion.cpp's sd-cli (text-to-image, editing). They make models above ~7B
scorable on the 16 GB runner under the same items, prompts and metrics as the PyTorch handlers.

The score belongs to the exact file that ran, not to the original weights: rows carry
extra.weights_quant, extra.weight_files (repo, file, revision, bytes) and a "gguf-<quant>" precision tag.
"""
from __future__ import annotations

import base64
import io
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path


def fetch(repo: str, pattern: str, exclude: str = "") -> dict:
    """The one file of `repo` whose path matches the regex `pattern`: {path, repo, file, revision, bytes}."""
    from huggingface_hub import HfApi, hf_hub_download

    def go():
        info = HfApi().model_info(repo)
        names = [s.rfilename for s in info.siblings or []]
        hit = [n for n in names if re.search(pattern, n, re.I) and not (exclude and re.search(exclude, n, re.I))]
        if len(hit) != 1:
            raise LookupError(f"{repo}: {len(hit)} files match {pattern!r}: {hit[:8]} of {names[:40]}")
        p = hf_hub_download(repo, hit[0], revision=info.sha)
        return {"path": p, "repo": repo, "file": hit[0], "revision": info.sha, "bytes": os.path.getsize(p)}

    return with_retry(go)


def with_retry(fn, tries: int = 6):
    for k in range(tries):
        try:
            return fn()
        except LookupError:
            raise
        except Exception as e:  # noqa: BLE001 - shared token: 1000 Hub requests per 5 min
            if k == tries - 1:
                raise
            wait = min(300, 20 * 2 ** k)
            print(f"retry {k + 1}/{tries} in {wait}s: {type(e).__name__}: {str(e)[:160]}", flush=True)
            time.sleep(wait)


def provenance(files: dict[str, dict]) -> dict:
    return {role: {k: v for k, v in f.items() if k != "path"} for role, f in files.items()}


class LlamaServer:
    """One llama-server process on localhost, stopped by close()."""

    def __init__(self, args: list[str], port: int = 8089, log: str = "llama-server.log"):
        self.base = f"http://127.0.0.1:{port}"
        exe = os.environ["LLAMA_SERVER"]
        self.log = Path(log)
        cmd = [exe, "--host", "127.0.0.1", "--port", str(port), "-t", str(os.cpu_count() or 1), *args]
        print("$", " ".join(cmd), flush=True)
        self._fh = open(self.log, "w")
        self.proc = subprocess.Popen(cmd, stdout=self._fh, stderr=subprocess.STDOUT)
        t0 = time.time()
        while True:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited with {self.proc.returncode}: {self.tail()}")
            try:
                with urllib.request.urlopen(self.base + "/health", timeout=5) as r:
                    if r.status == 200:
                        break
            except OSError:
                pass
            if time.time() - t0 > 1200:
                self.close()
                raise TimeoutError(f"llama-server not ready after 20 min: {self.tail()}")
            time.sleep(2)

    def tail(self, n: int = 1500) -> str:
        return self.log.read_text(errors="replace")[-n:]

    def post(self, path: str, body: dict, timeout: int = 1800) -> dict | list:
        req = urllib.request.Request(self.base + path, data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{path}: HTTP {e.code}: {e.read()[:400]!r}") from e

    def close(self) -> None:
        self.proc.terminate()
        try:
            self.proc.wait(20)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        self._fh.close()


# --------------------------------------------------------------------------- reranking (Qwen3-Reranker)
QWEN_BODY = "<Instruct>: {instruct}\n<Query>: {q}\n<Document>: {d}"


def gguf_field(path: str, key: str) -> str | None:
    from gguf import GGUFReader

    f = GGUFReader(path).fields.get(key)
    return f.contents() if f is not None else None


def qwen_reranker(opts: dict, prefix: str, suffix: str, instruct: str, max_len: int = 512):
    """fn(query, docs) -> P("yes") per document, through /rerank. The prompt is the GGUF's own "rerank"
    template, which must equal the PyTorch handler's prompt; the file is refused otherwise. Documents are
    cut so that the whole prompt stays within max_len tokens, as in the PyTorch handler."""
    f = fetch(opts["repo"], opts["file"])
    tpl = gguf_field(f["path"], "tokenizer.chat_template.rerank")
    want = prefix + QWEN_BODY.format(instruct=instruct, q="{query}", d="{document}") + suffix
    if tpl != want:
        raise ValueError(f"{f['repo']}/{f['file']}: rerank template differs from the protocol's prompt: {tpl!r}")
    srv = LlamaServer(["-m", f["path"], "--reranking", "-c", "4096", "-b", "2048", "-ub", "512", "-np", "4"])
    count = lambda s: len(srv.post("/tokenize", {"content": s, "parse_special": True})["tokens"])  # noqa: E731
    fixed = count(prefix) + count(suffix)
    stats = {"truncated_docs": 0}

    def cut(q: str, d: str) -> str:
        head = count(QWEN_BODY.format(instruct=instruct, q=q, d=""))
        toks = srv.post("/tokenize", {"content": d})["tokens"]
        room = max_len - fixed - head
        if len(toks) <= room:
            return d
        stats["truncated_docs"] += 1
        return srv.post("/detokenize", {"tokens": toks[:room]})["content"]

    def run(q: str, docs: list[str]) -> list[float]:
        r = srv.post("/rerank", {"query": q, "documents": [cut(q, d) for d in docs]})
        s = [None] * len(docs)
        for x in r["results"]:
            s[x["index"]] = float(x["relevance_score"])
        if any(v is None for v in s):
            raise RuntimeError(f"rerank returned {len(r['results'])} of {len(docs)} scores")
        return s

    run.files, run.stats, run.close = provenance({"model": f}), stats, srv.close
    return run


# --------------------------------------------------------------------------- speech recognition
def wav_b64(audio, sr: int = 16000) -> str:
    import soundfile as sf

    buf = io.BytesIO()
    sf.write(buf, audio, sr, format="WAV", subtype="PCM_16")
    return base64.b64encode(buf.getvalue()).decode()


def peft_to_gguf(repo: str) -> dict:
    """The PEFT adapter that a model repo ships next to its weights, converted with llama.cpp's own script.
    Granite Speech 3.x needs its adapter for audio, and GGUF conversions of the weights leave it out."""
    import sys
    import tempfile

    cfg, f = fetch(repo, r"^adapter_config\.json$"), fetch(repo, r"^adapter_model\.safetensors$")
    out = Path(tempfile.mkdtemp()) / "adapter-f16.gguf"
    cmd = [sys.executable, os.environ["LLAMA_SRC"] + "/convert_lora_to_gguf.py", str(Path(cfg["path"]).parent),
           "--base-model-id", repo, "--outtype", "f16", "--outfile", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if r.returncode != 0 or not out.exists():
        raise RuntimeError(f"adapter conversion exit {r.returncode}: {(r.stdout + r.stderr)[-1200:]}")
    return f | {"path": str(out)}


def audio_transcriber(opts: dict):
    """fn(audio) -> text with an audio LLM (GGUF + audio projector), greedy, one fixed instruction (`prompt`),
    or the model's own transcription format (`raw_prompt`, {audio} marks the clip)."""
    files = {"model": fetch(opts["repo"], opts["file"], exclude="mmproj"),
             "mmproj": fetch(opts.get("mmproj_repo", opts["repo"]), opts["mmproj"])}
    if opts.get("peft_adapter"):
        files["adapter"] = peft_to_gguf(opts["peft_adapter"])
    srv = LlamaServer(["-m", files["model"]["path"], "--mmproj", files["mmproj"]["path"], "--jinja",
                       *(["--lora", files["adapter"]["path"]] if "adapter" in files else []),
                       "-c", str(opts.get("ctx", 4096)), "-np", "1", *opts.get("server_args", [])])
    stats = {"hit_token_limit": 0}
    with urllib.request.urlopen(srv.base + "/props", timeout=60) as r:
        marker = json.loads(r.read()).get("media_marker") or "<__media__>"

    def raw(a) -> str:
        """The model's own transcription prompt, which its chat template cannot express."""
        r = srv.post("/completion", {
            "prompt": {"prompt_string": opts["raw_prompt"].replace("{audio}", marker), "multimodal_data": [wav_b64(a)]},
            "temperature": 0, "top_k": 1, "seed": 0, "n_predict": 400})
        stats["hit_token_limit"] += r.get("stop_type") == "limit"
        return r["content"]

    def run(a) -> str:
        if "raw_prompt" in opts:
            return raw(a)
        r = srv.post("/v1/chat/completions", {
            "messages": [{"role": "user", "content": [
                {"type": "input_audio", "input_audio": {"data": wav_b64(a), "format": "wav"}},
                {"type": "text", "text": opts["prompt"]}]}],
            "temperature": 0, "top_k": 1, "seed": 0, "max_tokens": 400} | opts.get("request", {}))
        c = r["choices"][0]
        stats["hit_token_limit"] += c.get("finish_reason") == "length"
        return c["message"].get("content") or ""

    run.files, run.stats, run.close = provenance(files), stats, srv.close
    return run


# --------------------------------------------------------------------------- stable-diffusion.cpp
def sd_command(exe: str, files: dict[str, dict], opts: dict, *, prompt: str, seed: int, size: int, out: str,
               ref: str = "") -> list[str]:
    cmd = [exe]
    for role, f in files.items():
        if role == "lora":
            continue
        cmd += [f"--{role}", f["path"]]
    if "lora" in files:  # few-step distillation adapter
        p = Path(files["lora"]["path"])
        cmd += ["--lora-model-dir", str(p.parent)]
        prompt = f"{prompt}<lora:{p.stem}:1>"
    if ref:
        cmd += ["-r", ref]
    return cmd + ["-p", prompt, "-W", str(size), "-H", str(size), "--steps", str(opts["steps"]),
                  "--cfg-scale", str(opts["guidance"]), "--sampling-method", opts.get("sampler", "euler"),
                  "--seed", str(seed), "-t", str(os.cpu_count() or 1), "-o", out, *opts.get("args", [])]


def sd_generator(opts: dict):
    """fn(prompt, seed, size, ref_image=None) -> PIL image; one sd-cli process per image."""
    import tempfile

    from PIL import Image

    files = {role: fetch(spec[0], spec[1], *(spec[2:3])) for role, spec in opts["files"].items()}
    exe, tmp = os.environ["SD_CLI"], Path(tempfile.mkdtemp())

    def run(prompt: str, seed: int, size: int, ref=None):
        out, rp = tmp / "out.png", ""
        out.unlink(missing_ok=True)
        if ref is not None:
            rp = str(tmp / "ref.png")
            ref.save(rp)
        cmd = sd_command(exe, files, opts, prompt=prompt, seed=seed, size=size, out=str(out), ref=rp)
        r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
        if r.returncode != 0 or not out.exists():
            raise RuntimeError(f"sd-cli exit {r.returncode}: {(r.stdout + r.stderr)[-1200:]}")
        with Image.open(out) as im:
            return im.convert("RGB")

    run.files = provenance(files)
    return run
