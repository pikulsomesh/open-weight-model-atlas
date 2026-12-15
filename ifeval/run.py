"""One IFEval shard: serve a GGUF with llama-server, generate greedily, score with lm-eval's checker.

  python ifeval/run.py --server llama-bin/llama-server --repo R --file F --model-id M \
      --shard 0/4 --out results/x.json [--chat 1] [--max-tokens 1280] [--limit N]

Writes per-prompt responses and the four IFEval accuracies' raw counts so merge.py can pool
shards and bootstrap over prompts.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

THINK = re.compile(r"<think>.*?(</think>|$)", re.S)


def post(url: str, body: dict, timeout: int = int(os.environ.get("REQ_TIMEOUT", 7200))) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def retry(fn, tries: int = 8):
    """The shared HF_TOKEN hits the Hub's rate limit when many jobs start together: back off and retry."""
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            wait = min(300, 20 * 2 ** k)
            print(f"retry in {wait}s after {type(e).__name__}: {str(e)[:160]}", flush=True)
            time.sleep(wait)


def wait_ready(base: str, proc, limit: int = 900) -> None:
    t0 = time.time()
    while time.time() - t0 < limit:
        if proc.poll() is not None:
            raise RuntimeError(f"llama-server exited with {proc.returncode}")
        try:
            with urllib.request.urlopen(base + "/health", timeout=5) as r:
                if r.status == 200:
                    return
        except Exception:  # noqa: BLE001 - not up yet
            pass
        time.sleep(3)
    raise TimeoutError("llama-server did not become ready")


def score_row(doc: dict, i: int, text: str, fin: str, ntok: int, reasoning: str, secs: float, process_results) -> dict:
    res = process_results(doc, [THINK.sub("", text).strip()])
    return {"i": i, "key": doc["key"], "response": text, "reasoning_chars": len(reasoning), "finish": fin,
            "tokens": ntok, "s": round(secs, 1), "prompt_strict": bool(res["prompt_level_strict_acc"]),
            "inst_strict": [bool(x) for x in res["inst_level_strict_acc"]],
            "prompt_loose": bool(res["prompt_level_loose_acc"]),
            "inst_loose": [bool(x) for x in res["inst_level_loose_acc"]]}


def write_out(a, rows: list[dict], build: str, t0: float, quant: str) -> int:
    import lm_eval

    out = {"model_id": a.model_id, "repo": a.repo, "file": a.file, "quant": quant, "shard": a.shard,
           "revision": getattr(a, "revision", ""),
           "chat_template": bool(a.chat), "max_tokens": a.max_tokens, "limit": a.limit, "n_prompts": len(rows),
           "llama_build": build, "lm_eval": getattr(lm_eval, "__version__", ""),
           "machine_id": os.environ.get("RUNNER_DESC", ""), "run_url": os.environ.get("RUN_URL", ""),
           "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "wall_s": round(time.time() - t0, 1), "rows": rows}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out))
    ps = sum(x["prompt_strict"] for x in rows) / max(1, len(rows))
    print(f"done {a.model_id} shard {a.shard}: {len(rows)} prompts, prompt_strict={ps:.3f}", flush=True)
    print("IFEVAL_JSON_BEGIN")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"} | {"prompt_strict": ps}))
    print("IFEVAL_JSON_END")
    return 0


def run_hf(a, docs: list, idx: list[int], process_results) -> int:
    """Greedy transformers generate in FP32 (small custom-architecture models only)."""
    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer

    torch.set_num_threads(os.cpu_count() or 4)
    tok = retry(lambda: AutoTokenizer.from_pretrained(a.repo, trust_remote_code=True))
    model = retry(lambda: AutoModelForCausalLM.from_pretrained(a.repo, trust_remote_code=True,
                                                               torch_dtype=getattr(torch, a.dtype))).eval()
    t0, rows = time.time(), []
    for j, i in enumerate(idx):
        p = docs[i]["prompt"]
        t1 = time.time()
        if a.chat and tok.chat_template:
            ids = tok.apply_chat_template([{"role": "user", "content": p}], add_generation_prompt=True,
                                          return_tensors="pt", return_dict=True)["input_ids"]
        else:
            ids = tok(p, return_tensors="pt").input_ids
        with torch.inference_mode():
            out = model.generate(ids, max_new_tokens=a.max_tokens, do_sample=False,
                                 pad_token_id=tok.pad_token_id or tok.eos_token_id)
        new = out[0, ids.shape[1]:]
        text = tok.decode(new, skip_special_tokens=True)
        fin = "length" if len(new) >= a.max_tokens else "stop"
        rows.append(score_row(docs[i], i, text, fin, len(new), "", time.time() - t1, process_results))
        if j % 20 == 0:
            ps = sum(x["prompt_strict"] for x in rows) / len(rows)
            print(f"[{j + 1}/{len(idx)}] prompt_strict={ps:.3f} tokens={len(new)} elapsed={time.time() - t0:.0f}s",
                  flush=True)
    a.file = f"original weights (transformers {a.dtype})"
    return write_out(a, rows, f"transformers {transformers.__version__}", t0, {"float32": "FP32", "bfloat16": "BF16"}.get(a.dtype, a.dtype))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--chat", type=int, default=1)
    ap.add_argument("--max-tokens", type=int, default=1280)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--out", required=True)
    ap.add_argument("--convert", default="llama-bin/conv/convert_hf_to_gguf.py")
    ap.add_argument("--backend", default="llama", choices=["llama", "hf"],
                    help="hf: transformers generate, for models llama.cpp cannot convert")
    ap.add_argument("--dtype", default="float32", help="hf backend weights/compute dtype")
    ap.add_argument("--quant", default="Q8_0", help="GGUF quant type of --file (recorded in the output)")
    ap.add_argument("--revision", default="", help="Hugging Face commit of --repo to download (pinned by plan.py)")
    a = ap.parse_args()

    from datasets import load_dataset
    from huggingface_hub import hf_hub_download
    from lm_eval.tasks.ifeval.utils import process_results

    docs = retry(lambda: list(load_dataset("google/IFEval", split="train")))
    k, n = map(int, a.shard.split("/"))
    idx = list(range(len(docs)))[k::n]
    if a.limit:
        idx = idx[: a.limit]
    if a.backend == "hf":
        return run_hf(a, docs, idx, process_results)
    if a.file:
        path = retry(lambda: hf_hub_download(a.repo, a.file, revision=a.revision or None, token=os.environ.get("HF_TOKEN") or None))
    else:  # no Q8_0 GGUF published: convert the original weights with llama.cpp's converter
        from huggingface_hub import snapshot_download

        work = Path(os.environ.get("IFEVAL_WORK", "work"))
        src = retry(lambda: snapshot_download(a.repo, local_dir=work / "hf", token=os.environ.get("HF_TOKEN") or None,
                                allow_patterns=["*.json", "*.safetensors", "*.model", "*.tiktoken", "*.txt", "*.py",
                                                "tokenizer*", "*.jinja"]))
        path = str(work / "model-q8_0.gguf")
        subprocess.run([sys.executable, a.convert, src, "--outtype", "q8_0", "--outfile", path], check=True)
        import shutil

        shutil.rmtree(work / "hf", ignore_errors=True)
        a.file = "converted from original weights: convert_hf_to_gguf.py --outtype q8_0"
    ctx = a.parallel * (a.max_tokens + 1024)
    port = 8089
    cmd = [a.server, "-m", path, "--host", "127.0.0.1", "--port", str(port), "-c", str(ctx), "-np", str(a.parallel),
           "-t", str(os.cpu_count() or 4), "--jinja", "-ngl", "0"]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    log = open(Path(a.out).with_suffix(".server.log"), "w")
    print(" ".join(cmd), flush=True)
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{port}"
    try:
        wait_ready(base, proc)
        try:
            build = json.loads(urllib.request.urlopen(base + "/props", timeout=10).read()).get("build_info", "")
        except Exception:  # noqa: BLE001
            build = ""

        def gen(i: int) -> dict:
            p = docs[i]["prompt"]
            t0 = time.time()
            if a.chat:
                r = post(base + "/v1/chat/completions", {
                    "messages": [{"role": "user", "content": p}], "temperature": 0, "top_k": 1,
                    "max_tokens": a.max_tokens, "seed": 0})
                ch = r["choices"][0]
                text, fin, ntok = ch["message"].get("content") or "", ch.get("finish_reason"), r["usage"]["completion_tokens"]
                reasoning = ch["message"].get("reasoning_content") or ""
            else:
                r = post(base + "/completion", {"prompt": p, "temperature": 0, "top_k": 1,
                                                 "n_predict": a.max_tokens, "seed": 0})
                text, fin, ntok, reasoning = r["content"], ("length" if r.get("stop_type") == "limit" else "stop"), r["tokens_predicted"], ""
            scored = THINK.sub("", text).strip()
            res = process_results(docs[i], [scored])
            return {"i": i, "key": docs[i]["key"], "response": text, "reasoning_chars": len(reasoning),
                    "finish": fin, "tokens": ntok, "s": round(time.time() - t0, 1),
                    "prompt_strict": bool(res["prompt_level_strict_acc"]),
                    "inst_strict": [bool(x) for x in res["inst_level_strict_acc"]],
                    "prompt_loose": bool(res["prompt_level_loose_acc"]),
                    "inst_loose": [bool(x) for x in res["inst_level_loose_acc"]]}

        t0, rows = time.time(), []
        with cf.ThreadPoolExecutor(a.parallel) as ex:
            for j, r in enumerate(ex.map(gen, idx)):
                rows.append(r)
                if j % 20 == 0:
                    ps = sum(x["prompt_strict"] for x in rows) / len(rows)
                    print(f"[{j + 1}/{len(idx)}] prompt_strict={ps:.3f} tokens={r['tokens']} "
                          f"elapsed={time.time() - t0:.0f}s", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(30)
        except subprocess.TimeoutExpired:
            proc.kill()
    import lm_eval

    out = {"model_id": a.model_id, "repo": a.repo, "file": a.file, "quant": a.quant, "shard": a.shard,
           "revision": getattr(a, "revision", ""),
           "chat_template": bool(a.chat), "max_tokens": a.max_tokens, "limit": a.limit, "n_prompts": len(rows),
           "llama_build": build, "lm_eval": lm_eval.__version__ if hasattr(lm_eval, "__version__") else "",
           "machine_id": os.environ.get("RUNNER_DESC", ""), "run_url": os.environ.get("RUN_URL", ""),
           "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "wall_s": round(time.time() - t0, 1), "rows": rows}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out))
    ps = sum(x["prompt_strict"] for x in rows) / max(1, len(rows))
    print(f"done {a.model_id} shard {a.shard}: {len(rows)} prompts, prompt_strict={ps:.3f}", flush=True)
    print("IFEVAL_JSON_BEGIN"); print(json.dumps({k: v for k, v in out.items() if k != "rows"}
                                                 | {"prompt_strict": ps})); print("IFEVAL_JSON_END")
    return 0


if __name__ == "__main__":
    sys.exit(main())
