"""Cross-modal arm: specialists vs an any-to-any generalist on audio and document inputs (v2).

  python -m bench.router.crossmodal --model qwen3_asr_0p6b --task asr --n 200
  python -m bench.router.crossmodal --model qwen25_omni_7b --task docvqa --n 200

Tasks (fixed, first N items, same order for every model):
  asr     LibriSpeech test-clean, word error rate (lower is better), simple normalisation
  docvqa  DocVQA validation, ANLS (higher is better, threshold 0.5)
All models run through llama-server (llama.cpp multimodal, ggml-org Q4_K_M GGUF + projector),
greedy decoding, same runner, so runtime and quantization match across arms.
"""
from __future__ import annotations

import argparse
import base64
import io
import os
import re
import time
from pathlib import Path

from router.serve import LlamaServer, resolve_gguf, server_args
from router.tree import load_catalog

from .common import machine_info, write_json

ASR_PROMPT = "Transcribe this audio exactly. Reply with the transcript only."
DOC_PROMPT = "{q}\nAnswer with a single word or short phrase taken from the document."


def _norm_text(s: str) -> list[str]:
    s = s.lower().replace("’", "'")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return s.split()


def wer_counts(ref: str, hyp: str) -> tuple[int, int]:
    """(edit distance in words, reference length)."""
    r, h = _norm_text(ref), _norm_text(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)], len(r)


def anls(pred: str, answers: list[str], tau: float = 0.5) -> float:
    def lev(a, b):
        d = list(range(len(b) + 1))
        for i in range(1, len(a) + 1):
            prev, d[0] = d[0], i
            for j in range(1, len(b) + 1):
                cur = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1]))
                prev, d[j] = d[j], cur
        return d[len(b)]
    p = " ".join(pred.strip().lower().split()).rstrip(".")
    best = 0.0
    for a in answers:
        a = " ".join(a.strip().lower().split())
        nl = lev(p, a) / max(len(p), len(a), 1)
        best = max(best, 1 - nl if nl < tau else 0.0)
    return best


def _data_url(b: bytes) -> str:
    mime = "image/png" if b[:8] == b"\x89PNG\r\n\x1a\n" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(b).decode()}"


def _wav16k(b: bytes) -> str:
    import numpy as np
    import soundfile as sf

    x, sr = sf.read(io.BytesIO(b), dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != 16000:  # LibriSpeech is already 16 kHz; linear resample as a fallback
        n = int(len(x) * 16000 / sr)
        x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype("float32")
    buf = io.BytesIO()
    sf.write(buf, x, 16000, format="WAV", subtype="PCM_16")
    return base64.b64encode(buf.getvalue()).decode()


def load_task(task: str, n: int) -> list[dict]:
    from datasets import Audio, Image, load_dataset

    items = []
    if task == "asr":
        last = None
        for repo, cfg, split in [("openslr/librispeech_asr", "clean", "test"),
                                 ("hf-audio/esb-datasets-test-only-sorted", "librispeech", "test.clean")]:
            try:
                ds = load_dataset(repo, cfg, split=split, streaming=True).cast_column("audio", Audio(decode=False))
                for i, r in enumerate(ds):
                    if i >= n:
                        break
                    items.append({"id": f"ls-{r.get('id', i)}", "audio": r["audio"]["bytes"],
                                  "ref": r.get("text") or r.get("transcription") or r.get("normalized_text")})
                print(f"asr data: {repo} ({len(items)} items)")
                break
            except Exception as e:
                last = e
                items = []
        if not items:
            raise RuntimeError(f"no ASR dataset reachable: {last}")
    elif task == "docvqa":
        ds = load_dataset("lmms-lab/DocVQA", "DocVQA", split="validation", streaming=True).cast_column("image", Image(decode=False))
        for i, r in enumerate(ds):
            if i >= n:
                break
            items.append({"id": f"docvqa-{r.get('questionId', i)}", "image": r["image"]["bytes"],
                          "question": r["question"], "answers": list(r["answers"])})
    else:
        raise ValueError(task)
    return items


def message(task: str, it: dict) -> list[dict]:
    if task == "asr":
        content = [{"type": "input_audio", "input_audio": {"data": _wav16k(it["audio"]), "format": "wav"}},
                   {"type": "text", "text": ASR_PROMPT}]
    else:
        content = [{"type": "image_url", "image_url": {"url": _data_url(it["image"])}},
                   {"type": "text", "text": DOC_PROMPT.format(q=it["question"])}]
    return [{"role": "user", "content": content}]


def save(args, rows, load_s, rss, t0):
    if args.task == "asr":
        metric, value = "wer", sum(r["edits"] for r in rows) / max(sum(r["ref_words"] for r in rows), 1)
    else:
        metric, value = "anls", sum(r["score"] for r in rows) / len(rows)
    write_json(args.out / f"crossmodal_{args.model}_{args.task}.json", {
        "model": args.model, "task": args.task, "metric": metric, "value": value, "n": len(rows),
        "errors": sum(1 for r in rows if r["error"]), "load_s": load_s, "rss_gb": rss,
        "wall_s": time.time() - t0, "machine": machine_info(), "items": rows})
    return metric, value


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--task", required=True, choices=["asr", "docvqa"])
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--out", type=Path, default=Path("bench/router/results"))
    args = ap.parse_args()

    cat = load_catalog()
    m = cat["models"][args.model]
    tok = os.environ.get("HF_TOKEN")
    path = resolve_gguf(m["gguf"], tok)
    extra = server_args(m["gguf"], tok) + ["--image-max-tokens", "1024"]
    items = load_task(args.task, args.n)
    rows, t0, rss = [], time.time(), None
    with LlamaServer(path, ctx=8192, extra=extra) as srv:
        for it in items:
            try:
                out = srv.chat(message(args.task, it), max_tokens=256 if args.task == "asr" else 32, stream=False)
                text, err = out["text"] or "", None
            except Exception as e:  # one bad item must not end the arm
                text, err, out = "", repr(e)[:300], {"total_s": None, "n_tokens": None}
            if args.task == "asr":
                e, nref = wer_counts(it["ref"], text)
                row = {"id": it["id"], "edits": e, "ref_words": nref, "score": e / max(nref, 1)}
            else:
                row = {"id": it["id"], "score": anls(text, it["answers"])}
            row.update(total_s=out["total_s"], n_tokens=out["n_tokens"], text=text[-500:], error=err)
            rows.append(row)
            print(f"{it['id']}: {row['score']:.3f} {out['total_s'] or 0:.1f}s {err or ''}", flush=True)
            if len(rows) % 20 == 0 or len(rows) == len(items):   # partial results survive a job timeout
                rss = srv.rss_gb() or rss
                save(args, rows, srv.load_s, rss, t0)
    metric, value = save(args, rows, srv.load_s, rss, t0)
    print(f"{args.model} {args.task}: {metric} {value:.4f} on {len(rows)} ({sum(1 for r in rows if r['error'])} errors)")


if __name__ == "__main__":
    main()
