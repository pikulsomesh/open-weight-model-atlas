"""One shard of MathVista testmini (1,000 questions) for a GGUF vision-language model served by llama-server.

Questions, images and prompts are the MathVista_MINI file of VLMEvalKit (the harness behind the OpenVLM
Leaderboard), sent as its default image-then-question prompt. Answers are greedy with thinking off and are
scored later by mathvista/merge.py with VLMEvalKit's own code.

  python mathvista/run.py --server llama-bin/llama-server --model-id Qwen/Qwen3.5-9B \
      --repo unsloth/Qwen3.5-9B-GGUF --file Qwen3.5-9B-Q4_K_M.gguf --mmproj mmproj-F16.gguf \
      --shard 0/6 --out results/x [--limit N]
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rail.run import Server, retry  # noqa: E402

TSV_URL = "https://opencompass.openxlab.space/utils/VLMEval/MathVista_MINI.tsv"
TSV_MD5 = "f199b98e178e5a2a20e7048f5dcb0464"  # VLMEvalKit, vlmeval/dataset/image_vqa.py, class MathVista
MAX_TOKENS = 2048


def load_rows(path: Path) -> list[dict]:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        retry(lambda: urllib.request.urlretrieve(TSV_URL, path))
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    if md5 != TSV_MD5:
        raise SystemExit(f"MathVista_MINI.tsv has md5 {md5}, expected {TSV_MD5}")
    csv.field_size_limit(1 << 30)
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    images = {r["index"]: r["image"] for r in rows}
    for r in rows:  # VLMEvalKit stores a repeated image as the index of the row that holds it
        if len(r["image"]) <= 64:
            r["image"] = images[r["image"]]
    return rows


def chat_body(image_b64: str, question: str, max_tokens: int = MAX_TOKENS) -> dict:
    head = base64.b64decode(image_b64[:16])
    mime = "image/png" if head.startswith(b"\x89PNG") else "image/jpeg"
    return {"messages": [{"role": "user", "content": [
                {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{image_b64}"}},
                {"type": "text", "text": question}]}],
            "temperature": 0, "top_k": 1, "seed": 0, "max_tokens": max_tokens, "cache_prompt": False,
            "chat_template_kwargs": {"enable_thinking": False}}


def main() -> int:
    ap = argparse.ArgumentParser()
    for name in ("server", "model-id", "repo", "file", "mmproj", "out"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    from huggingface_hub import HfApi, hf_hub_download

    k, n = map(int, a.shard.split("/"))
    rows = load_rows(Path("mvdata/MathVista_MINI.tsv"))
    todo = rows[k::n]
    if a.limit:
        todo = rows[:: max(1, len(rows) // a.limit)][: a.limit]
    sha = retry(lambda: HfApi().model_info(a.repo)).sha
    model, mmproj = (retry(lambda f=f: hf_hub_download(a.repo, f, revision=sha)) for f in (a.file, a.mmproj))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "run_config.json").write_text(json.dumps({
        "model_id": a.model_id, "repo": a.repo, "file": a.file, "mmproj": a.mmproj, "revision": sha,
        "file_bytes": os.path.getsize(model), "shard": a.shard, "limit": a.limit, "max_tokens": MAX_TOKENS,
        "llama_ref": os.environ.get("LLAMA_REF", ""), "run_url": os.environ.get("RUN_URL", "")}, indent=1))
    server = Server(a.server, ["-m", model, "--mmproj", mmproj, "--no-mmproj-offload", "-c", "12288", "-np", "1",
                               "--cache-ram", "0", "--jinja", "--reasoning", "off"], out / "server.log")
    t_all = time.time()
    try:
        with open(out / "predictions.jsonl", "w", encoding="utf-8") as fh:
            for j, r in enumerate(todo, 1):
                t0, rec = time.time(), {"index": r["index"], "prediction": "", "error": None}
                for attempt in range(2):
                    try:
                        x = server.chat(chat_body(r["image"], r["question"]))
                        c, u = x["choices"][0], x.get("usage") or {}
                        rec.update(prediction=(c["message"].get("content") or "").strip(), error=None,
                                   hit_cap=c.get("finish_reason") == "length",
                                   n_in=u.get("prompt_tokens"), n_out=u.get("completion_tokens"))
                        break
                    except Exception as e:  # noqa: BLE001 - recorded; merge.py marks the model incomplete
                        rec["error"] = f"{type(e).__name__}: {e}"[:300]
                rec["s"] = round(time.time() - t0, 1)
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
                if a.limit or j % 10 == 0:
                    print(f"[{j}/{len(todo)}] {(time.time() - t_all) / j:.0f} s/item in={rec.get('n_in')} "
                          f"out={rec.get('n_out')} gold={r['answer']!r} err={rec['error']} "
                          f"{rec['prediction'][-120:]!r}", flush=True)
    finally:
        server.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
