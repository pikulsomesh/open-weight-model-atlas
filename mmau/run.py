"""One MMAU test-mini shard with a GGUF audio LLM served by llama-server (audio via --mmproj).

  python mmau/run.py --server llama-bin/llama-server --repo ggml-org/Qwen2.5-Omni-7B-GGUF \
      --file Qwen2.5-Omni-7B-Q4_K_M.gguf --mmproj mmproj-Qwen2.5-Omni-7B-Q8_0.gguf \
      --model-id Qwen/Qwen2.5-Omni-7B --shard 0/4 --out results/x.json [--limit N]

Questions and answers: MMAU v05.15.25 test-mini (1,000 items, mmau-test-mini.json in the MMAU GitHub
repo); audio: the gamma-lab-umd/MMAU-test-mini dataset on the Hub. Scoring follows MMAU's
evaluation.py rule: correct if every word of the answer appears in the output and no word that only
an incorrect choice has does. Purpose: check that a quantized file keeps the audio understanding its
published (BF16) MMAU score reflects; the result is a test-mini number, not the leaderboard's test split.
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tarfile
import time
import urllib.request
from pathlib import Path

QA_URL = "https://raw.githubusercontent.com/Sakshi113/MMAU/main/mmau-test-mini.json"
AUDIO_REPO = "gamma-lab-umd/MMAU-test-mini"
WORD = re.compile(r"\b\w+\b")


def words(t: str) -> set[str]:
    return set(WORD.findall(t.lower()))


def correct(answer: str, output: str, choices: list[str]) -> bool:
    out, ans = words(output), words(answer)
    if not out:
        return False
    wrong = set()
    for c in choices:
        cw = words(c)
        if cw != ans:
            wrong |= cw - ans
    return ans <= out and out.isdisjoint(wrong)


def post(url: str, body: dict, timeout: int = 1800) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def retry(fn, tries: int = 6):
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(min(240, 15 * 2 ** k))
            print(f"retry after {type(e).__name__}: {str(e)[:160]}", flush=True)


def wait_ready(base: str, proc, limit: int = 900) -> None:
    t0 = time.time()
    while time.time() - t0 < limit:
        if proc.poll() is not None:
            raise RuntimeError(f"llama-server exited with {proc.returncode}")
        try:
            with urllib.request.urlopen(base + "/health", timeout=5) as r:
                if r.status == 200:
                    return
        except Exception:  # noqa: BLE001
            pass
        time.sleep(3)
    raise TimeoutError("llama-server did not become ready")


def audio_dir(work: Path) -> Path:
    """Fetch the test-mini audio (tarball or parquet layout) and return the folder of <id>.wav files."""
    from huggingface_hub import list_repo_files, snapshot_download

    files = retry(lambda: list_repo_files(AUDIO_REPO, repo_type="dataset", token=os.environ.get("HF_TOKEN") or None))
    print("dataset files:", files[:30], flush=True)
    local = Path(retry(lambda: snapshot_download(AUDIO_REPO, repo_type="dataset", local_dir=work / "ds",
                                                 token=os.environ.get("HF_TOKEN") or None)))
    out = work / "wav"
    out.mkdir(parents=True, exist_ok=True)
    for tf in list(local.rglob("*.tar.gz")) + list(local.rglob("*.tar")) + list(local.rglob("*.tgz")):
        with tarfile.open(tf) as t:
            t.extractall(out)
    for wav in local.rglob("*.wav"):
        dst = out / wav.name
        if not dst.exists():
            dst.symlink_to(wav.resolve())
    for pq in local.rglob("*.parquet"):
        import pandas as pd

        df = pd.read_parquet(pq)
        print("parquet", pq.name, list(df.columns), {c: type(df[c].iloc[0]).__name__ for c in df.columns}, flush=True)
        acol = next((c for c in df.columns if c.lower() in ("audio", "audio_file", "wav", "audio_data")), None) or \
            next((c for c in df.columns if isinstance(df[c].iloc[0], dict) and "bytes" in df[c].iloc[0]), None)
        a0 = df[acol].iloc[0] if acol else None
        print("audio column", acol, {k: (v[:80] if isinstance(v, str) else type(v).__name__) for k, v in a0.items()}
              if isinstance(a0, dict) else type(a0).__name__, "| other:", str(df.get("other_attributes", pd.Series([""])).iloc[0])[:300], flush=True)
        idcols = [c for c in ("id", "audio_id", "question_id", "uid") if c in df.columns]
        if acol is None:
            continue
        for _, r in df.iterrows():
            a = r[acol]
            data = a.get("bytes") if isinstance(a, dict) else a
            names = [Path(str(a.get("path"))).stem] if isinstance(a, dict) and a.get("path") else []
            names += [Path(str(r[c])).stem for c in idcols]
            if "other_attributes" in df.columns:   # JSON string with the item's id / audio_id
                try:
                    oa = json.loads(r["other_attributes"]) if isinstance(r["other_attributes"], str) else {}
                except ValueError:
                    oa = {}
                names += [Path(str(oa[k])).stem for k in ("id", "audio_id") if oa.get(k)]
            if data is None:
                continue
            for nm in dict.fromkeys(names):
                if nm and nm != "None":
                    (out / f"{nm}.wav").write_bytes(data)
    found = {p.stem: p for p in out.rglob("*.wav")}
    print(f"audio files: {len(found)}", flush=True)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--file", required=True)
    ap.add_argument("--mmproj", required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--parallel", type=int, default=2)
    ap.add_argument("--max-tokens", type=int, default=64)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    from huggingface_hub import hf_hub_download

    items = json.loads(urllib.request.urlopen(QA_URL, timeout=60).read())
    k, n = map(int, a.shard.split("/"))
    items = items[k::n]
    if a.limit:
        items = items[: a.limit]
    work = Path(os.environ.get("MMAU_WORK", "work"))
    wavs = {p.stem: p for p in audio_dir(work).rglob("*.wav")}
    tok = os.environ.get("HF_TOKEN") or None
    model = retry(lambda: hf_hub_download(a.repo, a.file, token=tok))
    mmproj = retry(lambda: hf_hub_download(a.repo, a.mmproj, token=tok))
    port = 8091
    # one core left free and the server niced: 7B shards that kept all 4 cores busy lost their runner
    # mid-run ("lost communication with the server"), likely a starved runner agent
    cmd = ["nice", "-n", "10", a.server, "-m", model, "--mmproj", mmproj, "--host", "127.0.0.1", "--port", str(port),
           "-c", str(a.parallel * 4096), "-np", str(a.parallel), "-t", str(max(1, (os.cpu_count() or 4) - 1)), "--jinja",
           "-ngl", "0", "--no-mmproj-offload"]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    log = open(Path(a.out).with_suffix(".server.log"), "w")
    print(" ".join(cmd), flush=True)
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{port}"
    t0 = time.time()
    try:
        wait_ready(base, proc)
        try:
            build = json.loads(urllib.request.urlopen(base + "/props", timeout=10).read()).get("build_info", "")
        except Exception:  # noqa: BLE001
            build = ""

        def ask(it: dict) -> dict:
            stem = Path(it["audio_id"]).stem
            p = wavs.get(stem)
            if p is None:
                return {"id": it["id"], "missing_audio": True}
            choices = it["choices"]
            prompt = (f"{it['question']}\nChoose one of these options: " + "; ".join(choices) +
                      ".\nAnswer with the option text only.")
            b64 = base64.b64encode(p.read_bytes()).decode()
            s0 = time.time()
            try:
                r = post(base + "/v1/chat/completions", {
                    "messages": [{"role": "user", "content": [
                        {"type": "input_audio", "input_audio": {"data": b64, "format": "wav"}},
                        {"type": "text", "text": prompt}]}],
                    "temperature": 0, "top_k": 1, "max_tokens": a.max_tokens, "seed": 0})
                text = r["choices"][0]["message"].get("content") or ""
                err = ""
            except Exception as e:  # noqa: BLE001
                text, err = "", f"{type(e).__name__}: {str(e)[:200]}"
            return {"id": it["id"], "task": it["task"], "difficulty": it.get("difficulty"), "answer": it["answer"],
                    "output": text, "error": err, "s": round(time.time() - s0, 1),
                    "correct": correct(it["answer"], text, choices)}

        rows = []
        with cf.ThreadPoolExecutor(a.parallel) as ex:
            for j, r in enumerate(ex.map(ask, items)):
                rows.append(r)
                if j % 25 == 0:
                    acc = sum(x.get("correct", False) for x in rows) / len(rows)
                    print(f"[{j + 1}/{len(items)}] acc={acc:.3f} s={r.get('s')} out={r.get('output', '')[:60]!r}",
                          flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(30)
        except subprocess.TimeoutExpired:
            proc.kill()
    out = {"model_id": a.model_id, "repo": a.repo, "file": a.file, "mmproj": a.mmproj, "shard": a.shard,
           "limit": a.limit, "n": len(rows), "llama_build": build,
           "machine_id": os.environ.get("RUNNER_DESC", ""), "run_url": os.environ.get("RUN_URL", ""),
           "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "wall_s": round(time.time() - t0, 1), "rows": rows}
    Path(a.out).write_text(json.dumps(out))
    acc = sum(x.get("correct", False) for x in rows) / max(1, len(rows))
    print(f"done {a.model_id} {a.file} shard {a.shard}: n={len(rows)} acc={acc:.3f}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
