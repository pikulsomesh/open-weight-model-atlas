"""Download a model repo before the eval, with patient retries on Hugging Face rate limits
(HTTP 429: every thread's jobs share one token's 1000-requests-per-5-minutes budget). After a
successful prefetch run_job.sh sets HF_HUB_OFFLINE=1, so the eval itself makes no Hub API calls.

  python -m quality.prefetch <repo_id> [<repo_id> ...]
Exit 0 if every repo is cached, 1 otherwise (the eval then runs online as a fallback)."""
from __future__ import annotations

import random
import sys
import time

SKIP = ["*.onnx", "*.onnx_data", "*.tflite", "*.msgpack", "*.h5", "*.ot", "*.mlmodel", "*.mlpackage/*",
        "onnx/*", "openvino/*", "coreml/*", "*.gguf", "flax_model*", "tf_model*", "rust_model*"]


def fetch(repo: str, tries: int = 8) -> bool:
    from huggingface_hub import snapshot_download

    for i in range(tries):
        try:
            p = snapshot_download(repo, ignore_patterns=SKIP)
            print(f"prefetch ok: {repo} -> {p}", flush=True)
            return True
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            wait = min(300, 30 * 2 ** i) + random.uniform(0, 20)
            if "429" not in msg and "rate limit" not in msg.lower() and i >= 2:
                print(f"prefetch failed (not a rate limit): {repo}: {msg[:300]}", flush=True)
                return False
            print(f"prefetch retry {i + 1}/{tries} for {repo} in {wait:.0f}s: {msg[:160]}", flush=True)
            time.sleep(wait)
    return False


if __name__ == "__main__":
    ok = all([fetch(r) for r in sys.argv[1:]])
    raise SystemExit(0 if ok else 1)
