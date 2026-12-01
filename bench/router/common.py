"""Shared helpers for the router pilot benchmarks."""
from __future__ import annotations

import json
import os
import signal
import platform
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MATH_SUFFIX = "\nPlease reason step by step, and put your final answer within \\boxed{}."
CODE_TEMPLATE = ("Complete the following Python function. Reply with the complete function "
                 "in a single ```python code block.\n\n```python\n{prompt}```")


def retry(fn, tries: int = 6, base: float = 10.0):
    """Call fn(), retrying transient Hub/network errors with exponential backoff."""
    import time
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # HfHubHTTPError (429/5xx), connection resets
            if k == tries - 1:
                raise
            wait = base * 2 ** k
            print(f"retry {k + 1}/{tries - 1} in {wait:.0f}s after {e.__class__.__name__}: {str(e)[:120]}", flush=True)
            time.sleep(wait)


def load_items(task: str, n: int | None = None) -> list[dict]:
    """Eval items with a gold sub-area label. gsm8k -> text.reasoning, humaneval -> text.coding."""
    if task in ("gsm8k", "humaneval"):
        from datasets import load_dataset
    if task == "gsm8k":
        ds = retry(lambda: load_dataset("openai/gsm8k", "main", split="test"))
        items = [{"id": f"gsm8k-{i}", "task": task, "label": "text.reasoning",
                  "prompt": r["question"] + MATH_SUFFIX, "route_text": r["question"],
                  "answer": r["answer"].split("####")[-1].strip().replace(",", "")}
                 for i, r in enumerate(ds)]
    elif task == "humaneval":
        ds = retry(lambda: load_dataset("openai/openai_humaneval", split="test"))
        items = [{"id": r["task_id"], "task": task, "label": "text.coding",
                  "prompt": CODE_TEMPLATE.format(prompt=r["prompt"]), "route_text": r["prompt"],
                  "src_prompt": r["prompt"], "test": r["test"], "entry_point": r["entry_point"]}
                 for r in ds]
    elif task == "prompts":
        items = [dict(json.loads(l), task="prompts") for l in (HERE / "prompts.jsonl").read_text().splitlines() if l]
        for it in items:
            it["route_text"] = it["prompt"]
    else:
        raise ValueError(task)
    return items[:n] if n else items


def router_training_set(per_class: int = 400, seed: int = 0) -> tuple[list[str], list[str]]:
    """Labeled requests for the text sub-areas, from TRAIN splits only (disjoint from every
    evaluation set): GSM8K train -> text.reasoning, MBPP train/validation -> text.coding,
    Dolly-15k summarization -> text.summarization, other Dolly categories -> text.chat."""
    import random
    from datasets import load_dataset

    rng = random.Random(seed)
    data = {"text.reasoning": [r["question"] for r in load_dataset("openai/gsm8k", "main", split="train")]}
    code = []
    for split in ("train", "validation"):
        code += [r["text"] for r in load_dataset("google-research-datasets/mbpp", "full", split=split)]
    data["text.coding"] = code
    dolly = load_dataset("databricks/databricks-dolly-15k", split="train")
    data["text.summarization"] = [f"{r['instruction']}\n\n{r['context']}" for r in dolly if r["category"] == "summarization"]
    data["text.chat"] = [r["instruction"] for r in dolly if r["category"] in
                         ("open_qa", "general_qa", "brainstorming", "creative_writing", "classification")]
    texts, labels = [], []
    for lab, xs in data.items():
        rng.shuffle(xs)
        texts += xs[:per_class]
        labels += [lab] * len(xs[:per_class])
    return texts, labels


def _num(s: str) -> float | None:
    s = s.replace(",", "").replace("$", "").strip().rstrip(".")
    try:
        return float(s)
    except ValueError:
        m = re.findall(r"-?\d+(?:\.\d+)?", s)
        return float(m[-1]) if m else None


def score_gsm8k(item: dict, text: str) -> bool:
    boxed = re.findall(r"\\boxed\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", text)
    pred = _num(boxed[-1]) if boxed else _num(text[-200:])
    gold = _num(item["answer"])
    return pred is not None and gold is not None and abs(pred - gold) < 1e-6


def score_humaneval(item: dict, text: str, timeout: float = 15.0) -> bool:
    """Run the HumanEval unit tests on the model's code in a subprocess (ephemeral CI runner only)."""
    blocks = re.findall(r"```(?:python|py)?\n(.*?)```", text, re.S)
    code = blocks[-1] if blocks else text
    imports = "\n".join(l for l in item["src_prompt"].splitlines() if l.startswith(("import ", "from ")))
    if f"def {item['entry_point']}" not in code:
        code = item["src_prompt"] + code   # model returned only the body
    program = f"{imports}\n{code}\n\n{item['test']}\ncheck({item['entry_point']})\n"
    # Own process group, so anything the generated code spawns is killed with it.
    p = subprocess.Popen([sys.executable, "-I", "-c", program], stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        return p.wait(timeout=timeout) == 0
    except subprocess.TimeoutExpired:
        return False
    finally:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass


def score(item: dict, text: str) -> bool:
    return score_gsm8k(item, text) if item["task"] == "gsm8k" else score_humaneval(item, text)


def machine_info() -> dict:
    info = {"platform": platform.platform(), "python": platform.python_version(), "machine": platform.machine()}
    try:
        import psutil
        info["cpu_count"] = psutil.cpu_count()
        info["ram_gb"] = round(psutil.virtual_memory().total / 1e9, 2)
    except ImportError:
        pass
    for cmd in (["lscpu"], ["sysctl", "-n", "machdep.cpu.brand_string"]):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=5).stdout
            if out:
                info["cpu"] = next((l.split(":", 1)[1].strip() for l in out.splitlines()
                                    if l.startswith("Model name")), out.strip()[:200])
                break
        except Exception:
            pass
    return info


def drop_caches() -> bool:
    """Evict the page cache so the next model load reads from disk (needs passwordless sudo)."""
    cmd = (["sudo", "sh", "-c", "sync; echo 3 > /proc/sys/vm/drop_caches"] if sys.platform.startswith("linux")
           else ["sudo", "purge"])
    try:
        return subprocess.run(cmd, capture_output=True, timeout=60).returncode == 0
    except Exception:
        return False


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str))
