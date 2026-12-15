"""One paired quantization-evaluation job: every quant of one model on one shard of one task, same machine.

  python qeval/run.py --job '<matrix job json>' --bin llama-bin --out results/

For each quant (in the planned order) the job downloads the GGUF at the pinned Hub revision, checks its SHA-256
against the Hub's LFS record, serves it with llama-server (or times it with llama-bench for task=speed), scores the
shard's items, deletes the file, and writes one JSON per quant with per-item rows and full provenance (model and GGUF
repo revisions, file hash, dataset revision, llama.cpp commit and build, CPU model, runner image, package versions,
decoding settings, prompt-template hash, run/job ids).

Tasks
  ifeval         google/IFEval (541), greedy, max 1280 new tokens, lm-eval's IFEval checker; score = mean of
                 prompt-level and instruction-level strict accuracy (as the atlas's IFEval rows).
  gpqa           GPQA Diamond (198), the simple-evals zero-shot CoT prompt, options shuffled with seed 1000+k
                 (identical to gpqa/run.py), greedy, budget 4096 tokens; modes nothink / forced / think.
  humanevalplus  HumanEval+ (164, EvalPlus), greedy, max 1024 new tokens; pass@1 on base and plus tests.
  gmmlu          Global-MMLU-Lite (CohereLabs), 0-shot, letter chosen from next-token log-probabilities after
                 "Answer:" (no generation, so no format failures).
  speed          llama-bench: prefill of 512/4096/16384 tokens (= time to first token) and 64-token decode
                 after 0/4096/16384 tokens of context, 3 timed repeats after one warm-up.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from importlib import metadata
from pathlib import Path

THINK = re.compile(r"<think>.*?(</think>|$)", re.S)
TOKEN = os.environ.get("HF_TOKEN") or None


# ---------------------------------------------------------------- helpers
def post(url: str, body: dict, timeout: int = 7200) -> dict:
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


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def pkg(name: str) -> str:
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return ""


def environment() -> dict:
    cpu = ""
    try:
        cpu = next((ln.split(":", 1)[1].strip() for ln in open("/proc/cpuinfo") if ln.lower().startswith("model name")), "")
        if not cpu:  # arm64 /proc/cpuinfo has no model name
            cpu = subprocess.run(["lscpu"], capture_output=True, text=True).stdout
            cpu = next((ln.split(":", 1)[1].strip() for ln in cpu.splitlines() if ln.startswith("Model name")), "")
    except Exception:  # noqa: BLE001
        pass
    mem = 0
    try:
        mem = int(next(ln.split()[1] for ln in open("/proc/meminfo") if ln.startswith("MemTotal"))) // 1024
    except Exception:  # noqa: BLE001
        pass
    return {"cpu_model": cpu, "n_cpu": os.cpu_count(), "mem_mb": mem, "arch": platform.machine(),
            "kernel": platform.release(), "python": platform.python_version(),
            "runner_image": f"{os.environ.get('ImageOS', '')} {os.environ.get('ImageVersion', '')}".strip(),
            "machine_id": os.environ.get("RUNNER_DESC", ""), "llama_sha": os.environ.get("LLAMA_SHA", ""),
            "packages": {p: pkg(p) for p in ("datasets", "huggingface_hub", "lm_eval", "evalplus", "bfcl-eval", "jsonschema", "langdetect",
                                              "immutabledict", "nltk") if pkg(p)},
            "run": {"repository": os.environ.get("GITHUB_REPOSITORY", ""), "run_id": os.environ.get("GITHUB_RUN_ID", ""),
                    "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""), "job": os.environ.get("JOB_NAME", ""),
                    "commit": os.environ.get("GITHUB_SHA", ""), "ref": os.environ.get("GITHUB_REF_NAME", "")}}


def dataset(repo: str, config: str | None, split: str):
    """Load a Hub dataset pinned to the commit it has now; return (rows, provenance)."""
    from datasets import load_dataset
    from huggingface_hub import HfApi

    rev = retry(lambda: HfApi(token=TOKEN).dataset_info(repo).sha)
    ds = retry(lambda: load_dataset(repo, config, split=split, revision=rev, token=TOKEN))
    return list(ds), {"repo": repo, "config": config, "split": split, "revision": rev, "n_total": len(ds)}


class Server:
    def __init__(self, bin_dir: str, model: str, ctx: int, parallel: int, log: Path, port: int = 8093):
        self.base = f"http://127.0.0.1:{port}"
        self.cmd = [f"{bin_dir}/llama-server", "-m", model, "--host", "127.0.0.1", "--port", str(port), "-c", str(ctx),
                    "-np", str(parallel), "-t", str(os.cpu_count() or 4), "--jinja", "-ngl", "0"]
        self.log = open(log, "w")

    def __enter__(self):
        print(" ".join(self.cmd), flush=True)
        self.proc = subprocess.Popen(self.cmd, stdout=self.log, stderr=subprocess.STDOUT)
        t0 = time.time()
        while time.time() - t0 < 900:
            if self.proc.poll() is not None:
                raise RuntimeError(f"llama-server exited with {self.proc.returncode}")
            try:
                with urllib.request.urlopen(self.base + "/health", timeout=5) as r:
                    if r.status == 200:
                        break
            except Exception:  # noqa: BLE001
                pass
            time.sleep(3)
        else:
            raise TimeoutError("llama-server did not become ready")
        try:
            self.props = json.loads(urllib.request.urlopen(self.base + "/props", timeout=10).read())
        except Exception:  # noqa: BLE001
            self.props = {}
        return self

    def __exit__(self, *exc):
        self.proc.terminate()
        try:
            self.proc.wait(30)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        self.log.close()

    def template_hash(self) -> str:
        t = self.props.get("chat_template") or ""
        return hashlib.sha256(t.encode()).hexdigest()[:16] if t else ""


def think_kwargs(job: dict, mode: str) -> dict:
    """Thinking off for mode nothink on models with a template switch; default otherwise."""
    if job["think"] == "toggle" and mode == "nothink":
        return {"chat_template_kwargs": {"enable_thinking": False}}
    return {}


def chat(srv: Server, job: dict, mode: str, prompt: str, max_tokens: int) -> dict:
    r = post(srv.base + "/v1/chat/completions", {"messages": [{"role": "user", "content": prompt}], "temperature": 0,
                                                  "top_k": 1, "max_tokens": max_tokens, "seed": 0,
                                                  **think_kwargs(job, mode)})
    ch = r["choices"][0]
    return {"text": ch["message"].get("content") or "", "reasoning": ch["message"].get("reasoning_content") or "",
            "finish": ch.get("finish_reason"), "tokens": r["usage"]["completion_tokens"]}


def shard(n_items: int, spec: str, limit: int) -> list[int]:
    k, n = map(int, spec.split("/"))
    idx = list(range(n_items))[k::n]
    return idx[:limit] if limit else idx


def pmap(fn, idx: list[int], parallel: int, label: str) -> list[dict]:
    rows, t0 = [], time.time()
    with cf.ThreadPoolExecutor(parallel) as ex:
        for j, r in enumerate(ex.map(fn, idx)):
            rows.append(r)
            if j % 10 == 0 or j == len(idx) - 1:
                acc = sum((x.get("score") or 0) for x in rows) / len(rows)
                print(f"[{label} {j + 1}/{len(idx)}] mean={acc:.3f} tokens={r.get('tokens')} "
                      f"elapsed={time.time() - t0:.0f}s", flush=True)
    return rows


# ---------------------------------------------------------------- tasks
class IFEval:
    max_tokens, parallel = 1280, 4

    def __init__(self, job):
        self.docs, self.data = dataset("google/IFEval", None, "train")
        from lm_eval.tasks.ifeval.utils import process_results

        self.score_fn = process_results
        self.settings = {"max_tokens": self.max_tokens, "chat_template": True, "decoding": "greedy (temperature 0, top_k 1)",
                         "scored_text": "reply with <think> blocks removed", "parallel_slots": self.parallel,
                         "score": "mean(prompt_level_strict, inst_level_strict)"}

    def items(self):
        return len(self.docs)

    def ctx(self):
        return self.parallel * (self.max_tokens + 1024)

    def run(self, srv, job, mode, idx):
        def one(i):
            d = self.docs[i]
            t0 = time.time()
            r = chat(srv, job, mode, d["prompt"], self.max_tokens)
            res = self.score_fn(d, [THINK.sub("", r["text"]).strip()])
            inst = [bool(x) for x in res["inst_level_strict_acc"]]
            ps = bool(res["prompt_level_strict_acc"])
            return {"item": d["key"], "score": (ps + sum(inst) / max(1, len(inst))) / 2, "prompt_strict": ps,
                    "inst_strict": inst, "prompt_loose": bool(res["prompt_level_loose_acc"]),
                    "inst_loose": [bool(x) for x in res["inst_level_loose_acc"]], "finish": r["finish"],
                    "tokens": r["tokens"], "reasoning_chars": len(r["reasoning"]), "s": round(time.time() - t0, 1),
                    "response": r["text"]}
        return pmap(one, idx, self.parallel, "ifeval")


class GPQA:
    parallel = 2
    TEMPLATE = ("Answer the following multiple choice question. The last line of your response should be of the "
                "following format: 'Answer: $LETTER' (without quotes) where LETTER is one of ABCD. Think step by step "
                "before answering.\n\n{q}\n\nA) {a}\nB) {b}\nC) {c}\nD) {d}")
    ANSWER = re.compile(r"(?i)answer\s*[:：]\s*\(?\s*([ABCD])\b")

    def __init__(self, job):
        rows, self.data = dataset("Idavidrein/gpqa", "gpqa_diamond", "train")
        self.budget = int(job["budget"])
        self.qs = []
        for k, r in enumerate(rows):
            opts = [r["Correct Answer"], r["Incorrect Answer 1"], r["Incorrect Answer 2"], r["Incorrect Answer 3"]]
            order = list(range(4))
            random.Random(1000 + k).shuffle(order)
            self.qs.append({"k": k, "q": r["Question"].strip(), "opts": [opts[i].strip() for i in order],
                            "gold": "ABCD"[order.index(0)], "id": r.get("Record ID", str(k))})
        self.settings = {"budget_tokens": self.budget, "prompt": "simple-evals zero-shot CoT", "option_shuffle_seed": "1000+k",
                         "decoding": "greedy (temperature 0, top_k 1, seed 0)", "parallel_slots": self.parallel,
                         "modes": "nothink: thinking disabled in the chat template; forced: default thinking, at the "
                                  "budget the thinking block is closed and 'Answer:' is forced (6 tokens); think: "
                                  "default thinking, truncated = wrong", "unanswered": "wrong"}

    def items(self):
        return len(self.qs)

    def ctx(self):
        return self.parallel * (self.budget + 2048)

    def run(self, srv, job, mode, idx):
        b = self.budget

        def one(i):
            it = self.qs[i]
            prompt = self.TEMPLATE.format(q=it["q"], a=it["opts"][0], b=it["opts"][1], c=it["opts"][2], d=it["opts"][3])
            t0 = time.time()
            forced = ""
            if mode == "forced":
                raw = post(srv.base + "/apply-template", {"messages": [{"role": "user", "content": prompt}]})["prompt"]
                r = post(srv.base + "/completion", {"prompt": raw, "n_predict": b, "temperature": 0, "top_k": 1,
                                                     "seed": 0, "cache_prompt": True})
                text, reasoning = r.get("content") or "", ""
                limited = r.get("stop_type") == "limit" or bool(r.get("stopped_limit"))
                used = int(r.get("tokens_predicted") or 0)
                if limited:
                    tail = ("\n</think>\n\n" if "<think>" in raw + text and "</think>" not in text else "\n") + "Answer:"
                    try:
                        r2 = post(srv.base + "/completion", {"prompt": raw + text + tail, "n_predict": 6, "temperature": 0,
                                                              "top_k": 1, "seed": 0, "cache_prompt": True})
                    except urllib.error.HTTPError as e:
                        print(f"forced tail failed for item {it['k']}: HTTP {e.code}", flush=True)
                        r2 = {"content": ""}
                    forced = tail + (r2.get("content") or "")
                    used += int(r2.get("tokens_predicted") or 0)
                full = text + forced
                final = THINK.sub("", full) if "</think>" in full else full.split("</think>")[-1]
                fin = "length" if limited else "stop"
            else:
                r = chat(srv, job, mode, prompt, b)
                final, reasoning, fin, used = THINK.sub("", r["text"]), r["reasoning"], r["finish"], r["tokens"]
                text = r["text"]
            hits = self.ANSWER.findall(final)
            pred = hits[-1].upper() if hits else None
            return {"item": it["k"], "record_id": it["id"], "gold": it["gold"], "pred": pred,
                    "score": float(pred == it["gold"]), "finish": fin, "forced": bool(forced), "tokens": used,
                    "reasoning_chars": len(reasoning) or len(text), "s": round(time.time() - t0, 1),
                    "tail": final[-300:]}
        return pmap(one, idx, self.parallel, f"gpqa-{mode}")


class HumanEvalPlus:
    max_tokens, parallel = 1024, 4
    PROMPT = ("Complete the following Python function. Reply with the complete function, including its signature and "
              "any imports it needs, in a single ```python code block.\n\n```python\n{p}\n```")

    def __init__(self, job):
        from evalplus.data import get_human_eval_plus

        self.problems = get_human_eval_plus()
        self.ids = sorted(self.problems, key=lambda t: int(t.split("/")[-1]))
        self.data = {"repo": "evalplus/HumanEvalPlus", "version": f"evalplus {pkg('evalplus')} default",
                     "n_total": len(self.ids)}
        self.settings = {"max_tokens": self.max_tokens, "prompt": self.PROMPT, "decoding": "greedy (temperature 0, top_k 1)",
                         "extraction": "last ```python block, evalplus.sanitize with the entry point; prompt prepended "
                                       "if the function is missing", "scoring": "evalplus.evaluate pass@1, base and plus "
                                       "tests, run without secrets in the environment", "parallel_slots": self.parallel}

    def items(self):
        return len(self.ids)

    def ctx(self):
        return self.parallel * (self.max_tokens + 1024)

    def extract(self, tid: str, text: str) -> str:
        p = self.problems[tid]
        blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
        code = blocks[-1] if blocks else text
        if f"def {p['entry_point']}" not in code:
            code = p["prompt"] + code
        try:
            from evalplus.sanitize import sanitize

            code = sanitize(code, p["entry_point"]) or code
        except Exception:  # noqa: BLE001
            pass
        return code

    def run(self, srv, job, mode, idx):
        def one(i):
            tid = self.ids[i]
            t0 = time.time()
            r = chat(srv, job, mode, self.PROMPT.format(p=self.problems[tid]["prompt"].strip()), self.max_tokens)
            text = THINK.sub("", r["text"])
            return {"item": tid, "solution": self.extract(tid, text), "finish": r["finish"], "tokens": r["tokens"],
                    "reasoning_chars": len(r["reasoning"]), "s": round(time.time() - t0, 1), "response": r["text"]}
        rows = pmap(one, idx, self.parallel, "humaneval+")
        return self.score(rows)

    def score(self, rows):
        work = Path(f"he_{time.time_ns()}")
        work.mkdir()
        samples = work / "samples.jsonl"
        have = {r["item"]: r["solution"] for r in rows}
        with open(samples, "w") as fh:  # evalplus wants every task: the rest of the shard gets an empty solution
            for tid in self.ids:
                fh.write(json.dumps({"task_id": tid, "solution": have.get(tid, "")}) + "\n")
        env = {k: v for k, v in os.environ.items() if not re.search(r"TOKEN|SECRET|KEY|PASSWORD", k, re.I)}
        # evalplus allows 4 GB per test process by default; 4 workers x 4 GB took down 16 GB runners (run
        # 49212729699 lost 3 jobs in evaluation). 2 workers x 2 GB stays well inside the runner.
        env["EVALPLUS_MAX_MEMORY_BYTES"] = str(2 * 1024 ** 3)
        subprocess.run([sys.executable, "-m", "evalplus.evaluate", "--dataset", "humaneval", "--samples", str(samples),
                        "--parallel", "2", "--i-just-wanna-run"], check=True, env=env)
        res = json.loads((work / "samples_eval_results.json").read_text())["eval"]
        for r in rows:
            e = (res.get(r["item"]) or [{}])[0]
            r["base_pass"] = e.get("base_status") == "pass"
            r["plus_pass"] = e.get("plus_status") == "pass" and r["base_pass"]
            r["score"] = float(r["plus_pass"])
        shutil.rmtree(work, ignore_errors=True)
        return rows


class GlobalMMLULite:
    parallel = 4
    PROMPT = ("The following is a multiple choice question. Reply with only the letter (A, B, C or D) of the correct "
              "answer.\n\n{q}\nA. {a}\nB. {b}\nC. {c}\nD. {d}")

    def __init__(self, job):
        self.langs = [x for x in job["langs"].split(",") if x]
        self.qs, self.data = [], {"repo": "CohereLabs/Global-MMLU-Lite", "split": "test", "languages": {}}
        for lang in self.langs:
            rows, prov = dataset("CohereLabs/Global-MMLU-Lite", lang, "test")
            self.data["languages"][lang] = {"revision": prov["revision"], "n": len(rows)}
            self.data["revision"] = prov["revision"]
            for r in rows:
                self.qs.append({"lang": lang, "id": r["sample_id"], "q": r["question"],
                                "opts": [r["option_a"], r["option_b"], r["option_c"], r["option_d"]],
                                "gold": str(r["answer"]).strip().upper()[:1],
                                "cs": r.get("cultural_sensitivity_label", ""), "subject": r.get("subject", "")})
        self.settings = {"prompt": self.PROMPT + " (English instruction for every language)",
                         "answer": "assistant turn prefilled with 'Answer:'; prediction = argmax next-token "
                                   "log-probability over A/B/C/D among the top 40 tokens; none in the top 40 = wrong",
                         "thinking": "disabled where the template allows", "parallel_slots": self.parallel}

    def items(self):
        return len(self.qs)

    def ctx(self):
        # per slot 8k tokens: some Global-MMLU-Lite items tokenize to >2k tokens in low-resource scripts
        # (2k per slot returned HTTP 400 in run 49212729699)
        return self.parallel * 8192

    def run(self, srv, job, mode, idx):
        def one(i):
            try:
                return one_(i)
            except urllib.error.HTTPError as e:  # keep the shard going; the item is flagged and dropped from pairs
                it = self.qs[i]
                print(f"gmmlu item {it['lang']}:{it['id']} HTTP {e.code}", flush=True)
                return {"item": f"{it['lang']}:{it['id']}", "lang": it["lang"], "cs": it["cs"], "subject": it["subject"],
                        "gold": it["gold"], "pred": None, "score": None, "error": f"HTTP {e.code}", "tokens": 0}

        def one_(i):
            it = self.qs[i]
            t0 = time.time()
            prompt = self.PROMPT.format(q=it["q"], a=it["opts"][0], b=it["opts"][1], c=it["opts"][2], d=it["opts"][3])
            raw = post(srv.base + "/apply-template", {"messages": [{"role": "user", "content": prompt}],
                                                       **think_kwargs(job, mode)})["prompt"]
            r = post(srv.base + "/completion", {"prompt": raw + "Answer:", "n_predict": 1, "n_probs": 40,
                                                 "temperature": 0, "top_k": 1, "seed": 0})
            cand = {}
            for step in (r.get("completion_probabilities") or [])[:1]:
                for t in step.get("top_logprobs") or step.get("probs") or []:
                    s = (t.get("token") if "token" in t else t.get("tok_str", "")).strip().strip("(").upper()
                    lp = t["logprob"] if "logprob" in t else __import__("math").log(max(t.get("prob", 0), 1e-12))
                    if s in ("A", "B", "C", "D") and (s not in cand or lp > cand[s]):
                        cand[s] = lp
            pred = max(cand, key=cand.get) if cand else None
            return {"item": f"{it['lang']}:{it['id']}", "lang": it["lang"], "cs": it["cs"], "subject": it["subject"],
                    "gold": it["gold"], "pred": pred, "score": float(pred == it["gold"]),
                    "letter_logprobs": {k: round(v, 4) for k, v in cand.items()}, "tokens": 0,
                    "s": round(time.time() - t0, 2)}
        return pmap(one, idx, self.parallel, "gmmlu")


class BFCL:
    """Berkeley Function Calling Leaderboard (bfcl-eval package data), AST categories simple_python and multiple,
    scored offline with BFCL's own ast_checker. Tools go through llama-server's OpenAI tool interface with the GGUF's
    embedded chat template (--jinja)."""
    max_tokens, parallel = 512, 4
    N = {"simple_python": 150, "multiple": 100}   # fixed random subsets (seed 0) of 400 and 200 items

    def __init__(self, job):
        import types
        from collections import defaultdict

        # the checker imports BFCL's model registry, which pulls every API client; it only needs underscore_to_dot
        stub = types.ModuleType("bfcl_eval.constants.model_config")
        stub.MODEL_CONFIG_MAPPING = defaultdict(lambda: types.SimpleNamespace(underscore_to_dot=False))
        sys.modules["bfcl_eval.constants.model_config"] = stub
        import bfcl_eval
        from bfcl_eval.constants.enums import Language
        from bfcl_eval.eval_checker.ast_eval.ast_checker import ast_checker

        self.check, self.lang = ast_checker, Language.PYTHON
        root = Path(bfcl_eval.__file__).parent / "data"
        self.qs = []
        for cat, n in self.N.items():
            fq = next(f for f in sorted(root.glob("BFCL_v*.json")) if re.fullmatch(rf"BFCL_v\d+_{cat}\.json", f.name))
            qs = [json.loads(ln) for ln in fq.read_text().splitlines() if ln.strip()]
            ans = {a["id"]: a["ground_truth"] for a in
                   (json.loads(ln) for ln in (root / "possible_answer" / fq.name).read_text().splitlines() if ln.strip())}
            for i in sorted(random.Random(0).sample(range(len(qs)), min(n, len(qs)))):
                q = qs[i]
                self.qs.append({"id": q["id"], "cat": cat, "messages": q["question"][0], "functions": q["function"],
                                "answer": ans[q["id"]]})
        self.data = {"repo": "bfcl-eval (PyPI)", "version": pkg("bfcl-eval") or pkg("bfcl_eval"),
                     "files": sorted(f.name for f in root.glob("BFCL_v*.json")
                                     if re.fullmatch(r"BFCL_v\d+_(simple_python|multiple)\.json", f.name)),
                     "subset": {k: f"{v} items, random.Random(0).sample, sorted" for k, v in self.N.items()}}
        self.settings = {"max_tokens": self.max_tokens, "decoding": "greedy (temperature 0, top_k 1, seed 0)",
                         "interface": "llama-server /v1/chat/completions with tools= (OpenAI format), GGUF chat "
                                      "template via --jinja; BFCL 'dict'/'float'/'tuple'/'any' types mapped to JSON "
                                      "schema; '.' in function names sent as '_' and mapped back",
                         "scoring": "bfcl_eval ast_checker (simple: exactly one call; multiple: right function among "
                                    "several); no tool call or unparseable arguments = wrong",
                         "thinking": "disabled where the template allows", "parallel_slots": self.parallel}

    def items(self):
        return len(self.qs)

    def ctx(self):
        return self.parallel * 6144

    @staticmethod
    def schema(p):
        if isinstance(p, dict):
            out = {}
            for k, v in p.items():
                if k == "type" and isinstance(v, str):  # a parameter may itself be NAMED "type" (dict value)
                    out[k] = {"dict": "object", "float": "number", "tuple": "array", "any": "string"}.get(v, v)
                else:
                    out[k] = BFCL.schema(v)
            return out
        if isinstance(p, list):
            return [BFCL.schema(x) for x in p]
        return p

    def run(self, srv, job, mode, idx):
        def one(i):
            it = self.qs[i]
            names = {f["name"].replace(".", "_"): f["name"] for f in it["functions"]}
            tools = [{"type": "function", "function": {"name": f["name"].replace(".", "_"),
                                                       "description": f.get("description", ""),
                                                       "parameters": self.schema(f["parameters"])}}
                     for f in it["functions"]]
            t0 = time.time()
            calls, err, text, fin, ntok = [], "", "", "", 0
            try:
                r = post(srv.base + "/v1/chat/completions", {"messages": it["messages"], "tools": tools,
                                                              "temperature": 0, "top_k": 1, "seed": 0,
                                                              "max_tokens": self.max_tokens, **think_kwargs(job, mode)})
                ch = r["choices"][0]
                text, fin, ntok = ch["message"].get("content") or "", ch.get("finish_reason"), r["usage"]["completion_tokens"]
                for tc in ch["message"].get("tool_calls") or []:
                    fn = tc.get("function", {})
                    args = fn.get("arguments")
                    args = json.loads(args) if isinstance(args, str) else (args or {})
                    calls.append({names.get(fn.get("name"), fn.get("name")): args})
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}: {e.read()[:200]!r}"
            except Exception as e:  # noqa: BLE001 - bad JSON arguments etc.
                err = f"{type(e).__name__}: {str(e)[:200]}"
            ok, etype = False, err or ("no_tool_call" if not calls else "")
            if calls:
                try:
                    res = self.check(it["functions"], calls, it["answer"], self.lang, it["cat"], "qeval")
                    ok, etype = bool(res["valid"]), res.get("error_type", "")
                except Exception as e:  # noqa: BLE001
                    etype = f"checker {type(e).__name__}"
            return {"item": it["id"], "cat": it["cat"], "score": float(ok), "n_calls": len(calls), "error": etype,
                    "calls": json.dumps(calls)[:1000], "finish": fin, "tokens": ntok, "s": round(time.time() - t0, 1),
                    "response": text[:1000]}
        return pmap(one, idx, self.parallel, "bfcl")


class JSONMode:
    """NousResearch/json-mode-eval (100 items): the prompt carries a JSON schema; the reply must be JSON that
    validates against it. No grammar or response_format constraint: this measures the model, not the sampler."""
    max_tokens, parallel = 1024, 4

    def __init__(self, job):
        rows, self.data = dataset("NousResearch/json-mode-eval", None, "train")
        self.qs = []
        for k, r in enumerate(rows):
            msgs = r["prompt"]
            if isinstance(msgs, str):
                msgs = json.loads(msgs) if msgs.strip().startswith("[") else [{"role": "user", "content": msgs}]
            sch = r["schema"]
            self.qs.append({"id": r.get("id", k) if r.get("id") is not None else k, "messages": msgs,
                            "schema": json.loads(sch) if isinstance(sch, str) else sch,
                            "ref": json.loads(r["completion"]) if isinstance(r["completion"], str) else r["completion"]})
        self.settings = {"max_tokens": self.max_tokens, "decoding": "greedy (temperature 0, top_k 1, seed 0)",
                         "constraint": "none (no grammar / response_format)",
                         "parse": "<think> removed; ```json fences stripped; first balanced JSON object",
                         "score": "schema_valid (jsonschema Draft 2020-12 validator); also exact match and leaf-field "
                                  "accuracy vs the reference completion", "thinking": "disabled where the template allows",
                         "parallel_slots": self.parallel}

    def items(self):
        return len(self.qs)

    def ctx(self):
        return self.parallel * 6144

    @staticmethod
    def extract(text: str):
        t = THINK.sub("", text).strip()
        m = re.search(r"```(?:json)?\s*(.*?)```", t, re.S)
        if m:
            t = m.group(1).strip()
        start = t.find("{")
        if start < 0:
            return None
        depth, ins, esc = 0, False, False
        for j, c in enumerate(t[start:], start):
            if ins:
                esc = (c == "\\") and not esc
                if c == '"' and not esc:
                    ins = False
                continue
            if c == '"':
                ins = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(t[start:j + 1])
                    except Exception:  # noqa: BLE001
                        return None
        return None

    @staticmethod
    def leaves(x, path=""):
        if isinstance(x, dict):
            for k, v in x.items():
                yield from JSONMode.leaves(v, f"{path}/{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                yield from JSONMode.leaves(v, f"{path}/{i}")
        else:
            yield path, x

    def run(self, srv, job, mode, idx):
        import jsonschema

        def one(i):
            it = self.qs[i]
            t0 = time.time()
            r = post(srv.base + "/v1/chat/completions", {"messages": it["messages"], "temperature": 0, "top_k": 1,
                                                          "seed": 0, "max_tokens": self.max_tokens,
                                                          **think_kwargs(job, mode)})
            ch = r["choices"][0]
            text = ch["message"].get("content") or ""
            obj = self.extract(text)
            valid, err = False, ""
            if obj is None:
                err = "no_json"
            else:
                try:
                    jsonschema.validate(obj, it["schema"])
                    valid = True
                except jsonschema.ValidationError as e:
                    err = f"schema: {e.message[:120]}"
                except jsonschema.SchemaError as e:
                    err = f"bad reference schema: {str(e)[:80]}"
            ref = dict(self.leaves(it["ref"]))
            got = dict(self.leaves(obj)) if obj is not None else {}
            field = sum(1 for k, v in ref.items() if k in got and got[k] == v) / max(1, len(ref))
            return {"item": str(it["id"]), "score": float(valid), "json_parsed": obj is not None,
                    "exact": obj == it["ref"], "field_acc": round(field, 4), "error": err,
                    "finish": ch.get("finish_reason"), "tokens": r["usage"]["completion_tokens"],
                    "s": round(time.time() - t0, 1), "response": text[:2000]}
        return pmap(one, idx, self.parallel, "jsonmode")


class LongCtx:
    """RULER-style synthetic long-context probes at two context lengths (default 8k and 30k tokens, inside every
    listed model's 32k+ window). To keep CPU prefill affordable each haystack is SHARED by several queries, so
    llama-server reuses the cached prefix and only the question differs; items in one haystack are therefore not
    independent (analysis bootstraps over haystacks).
      mk_niah  multi-key needle retrieval: 12 needles "One of the special magic numbers for <key> is: <7 digits>."
               in RULER's noise haystack; each query asks for one key; score = the exact number appears in the reply.
      vt       variable tracking: 4 chains of 4 assignments (VAR A = 12345, VAR B = VAR A, ...) spread through the
               haystack; each query asks for all variables equal to one chain's value; score = exact set match.
    Failures are recorded separately from quality: http error / context overflow, server crash (OOM), empty reply,
    reply cut at max_tokens."""
    parallel = 1
    NOISE = "The grass is green. The sky is blue. The sun is yellow. Here we go. There and back again. "
    WORDS = ("amber anchor apple arrow aspen badge banjo basil beacon birch bison blade bloom bolt brass breeze brick "
             "cabin cactus canal candle canyon cedar chalk cherry cider cliff clover cobalt comet coral cotton crane "
             "crystal dagger daisy delta denim dune eagle ember falcon fern fiddle flint forest fossil garnet geyser "
             "ginger glacier granite harbor hazel heron honey indigo island ivory jade jasper kettle lagoon lantern "
             "lemon lilac linen lotus magnet maple marble meadow mint nectar nickel oasis olive onyx orbit orchid otter "
             "pearl pepper pine plume prism quartz quill raven reef ripple river ruby saffron sage sapphire shell "
             "silver slate spruce summit thistle thunder topaz tulip velvet violet walnut willow zephyr").split()

    def __init__(self, job):
        self.lengths = [int(x) for x in str(job.get("lengths") or "8192,30720").split(",")]
        self.n_hay = int(job.get("haystacks") or 5)
        self.qs = []   # one entry per (length, task, haystack); queries inside
        for L in self.lengths:
            for task in ("mk_niah", "vt"):
                for h in range(self.n_hay):
                    self.qs.append({"length": L, "task": task, "hay": h})
        self.settings = {"lengths_tokens": self.lengths, "haystacks_per_length_task": self.n_hay,
                         "queries_per_haystack": {"mk_niah": 12, "vt": 4}, "haystack": "RULER noise sentences",
                         "decoding": "greedy (temperature 0, top_k 1, seed 0), max 64 new tokens, thinking off",
                         "shared_prefix": "haystack + question in one user turn; cache_prompt reuses the haystack",
                         "seeds": "random.Random(f'{length}-{task}-{haystack}')", "parallel_slots": 1}
        self.data = {"repo": "synthetic (qeval/run.py LongCtx)", "revision": "generator in this commit"}

    def items(self):
        return len(self.qs)

    def ctx(self):
        return max(self.lengths) + 2048

    def build(self, srv, spec):
        rng = random.Random(f"{spec['length']}-{spec['task']}-{spec['hay']}")
        if spec["task"] == "mk_niah":
            keys = rng.sample([f"{a}-{b}" for a in self.WORDS for b in self.WORDS if a != b], 12)
            facts = [(k, str(rng.randint(1000000, 9999999))) for k in keys]
            inserts = [f"One of the special magic numbers for {k} is: {v}." for k, v in facts]
            queries = [(f"What is the special magic number for {k} mentioned in the provided text? Answer with the "
                        f"number only.", {v}) for k, v in facts]
        else:
            chains, inserts, queries = [], [], []
            names = rng.sample(["".join(rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(5)) for _ in range(64)], 16)
            for c in range(4):
                val = str(rng.randint(10000, 99999))
                vs = names[4 * c: 4 * c + 4]
                inserts += [f"VAR {vs[0]} = {val}."] + [f"VAR {vs[j]} = VAR {vs[j - 1]}." for j in range(1, 4)]
                queries.append((f"Find all variables that are assigned the value {val} in the text above, directly or "
                                f"through other variables. Answer with the variable names only, separated by commas.",
                                set(vs)))
        # size the noise so haystack + inserts ~= target length in this model's own tokens
        unit = len(post(srv.base + "/tokenize", {"content": self.NOISE})["tokens"])
        n_units = max(10, (spec["length"] - 400) // max(1, unit))
        body = [self.NOISE] * n_units
        pos = sorted(rng.sample(range(1, n_units), len(inserts)))
        if spec["task"] == "vt":   # keep each chain in order through the document
            pass
        for p_, ins in sorted(zip(pos, inserts), reverse=True):
            body.insert(p_, ins + " ")
        hay = "".join(body)
        return hay, queries

    def run(self, srv, job, mode, idx):
        rows = []
        for i in idx:
            spec = self.qs[i]
            t0 = time.time()
            try:
                hay, queries = self.build(srv, spec)
                n_tok = len(post(srv.base + "/tokenize", {"content": hay})["tokens"])
            except Exception as e:  # noqa: BLE001
                rows.append({"item": f"{spec['task']}@{spec['length']}#{spec['hay']}:build", "score": None,
                             "error": f"build {type(e).__name__}"})
                continue
            for qn, (q, gold) in enumerate(queries):
                item = f"{spec['task']}@{spec['length']}#{spec['hay']}.{qn}"
                prompt = ("Below is a long text. Read it carefully and answer the question at the end.\n\n" + hay +
                          "\n\nQuestion: " + q)
                err, text, fin, ntok, alive = "", "", "", 0, True
                t1 = time.time()
                try:
                    r = post(srv.base + "/v1/chat/completions", {"messages": [{"role": "user", "content": prompt}],
                                                                  "temperature": 0, "top_k": 1, "seed": 0,
                                                                  "max_tokens": 64, "cache_prompt": True,
                                                                  **think_kwargs(job, mode)}, timeout=5400)
                    ch = r["choices"][0]
                    text = THINK.sub("", ch["message"].get("content") or "").strip()
                    fin, ntok = ch.get("finish_reason"), r["usage"]["completion_tokens"]
                    pt = r["usage"].get("prompt_tokens")
                except urllib.error.HTTPError as e:
                    err, pt = f"http_{e.code}", None
                except Exception as e:  # noqa: BLE001 - connection reset = server died (OOM)
                    alive = srv.proc.poll() is None
                    err, pt = ("server_crash" if not alive else f"{type(e).__name__}"), None
                if err:
                    score = None
                elif not text:
                    score, err = 0.0, "empty"
                elif spec["task"] == "mk_niah":
                    score = float(next(iter(gold)) in text)
                else:
                    got = set(re.findall(r"\b[A-Z]{5}\b", text))
                    score = float(got == gold)
                rows.append({"item": item, "task_kind": spec["task"], "length": spec["length"], "hay": spec["hay"],
                             "score": score, "error": err, "invalid": err in ("empty",) or (fin == "length"),
                             "finish": fin, "tokens": ntok, "prompt_tokens": pt, "haystack_tokens": n_tok,
                             "s": round(time.time() - t1, 1), "response": text[:300]})
                if not alive:
                    return rows
            print(f"[longctx {spec['task']}@{spec['length']} hay {spec['hay']}] "
                  f"acc={sum((r.get('score') or 0) for r in rows if r.get('length') == spec['length']) / max(1, len([r for r in rows if r.get('length') == spec['length']])):.3f} "
                  f"elapsed={time.time() - t0:.0f}s", flush=True)
        return rows


TASKS = {"ifeval": IFEval, "gpqa": GPQA, "humanevalplus": HumanEvalPlus, "gmmlu": GlobalMMLULite,
         "bfcl": BFCL, "jsonmode": JSONMode, "longctx": LongCtx}


def run_speed(job: dict, path: str, bin_dir: str, limit: int) -> list[dict]:
    reps = "1" if limit else "3"
    plan = [["-p", "512,4096" if limit else "512,4096,16384", "-n", "0"],
            ["-p", "0", "-n", "64", "-d", "0,4096" if limit else "0,4096,16384"]]
    rows = []
    for args in plan:
        cmd = [f"{bin_dir}/llama-bench", "-m", path, "-t", str(os.cpu_count() or 4), "-r", reps, "-o", "json", *args]
        print(" ".join(cmd), flush=True)
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode:
            print(p.stderr[-2000:], flush=True)
            raise RuntimeError(f"llama-bench exit {p.returncode}")
        for res in json.loads(p.stdout):
            n_p, n_g, d = res.get("n_prompt", 0), res.get("n_gen", 0), res.get("n_depth", 0)
            test = f"pp{n_p}" if n_p else f"tg{n_g}" + (f"@d{d}" if d else "")
            samples_ns = res.get("samples_ns") or []
            rows.append({"item": test, "test": test, "n_prompt": n_p, "n_gen": n_g, "depth": d,
                         "tok_s_mean": res.get("avg_ts"), "tok_s_sd": res.get("stddev_ts"),
                         "tok_s_samples": res.get("samples_ts"),
                         # prefill time of n_prompt tokens = time to first token (template/tokenizer time excluded)
                         "ttft_s_samples": [round(ns / 1e9, 3) for ns in samples_ns] if n_p else None,
                         "build": f"{res.get('build_number', '')}-{res.get('build_commit', '')}",
                         "flash_attn": res.get("flash_attn"), "n_threads": res.get("n_threads"),
                         "n_batch": res.get("n_batch"), "n_ubatch": res.get("n_ubatch"), "type_k": res.get("type_k"),
                         "cpu_info": res.get("cpu_info"), "score": 0})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", required=True)
    ap.add_argument("--bin", default="llama-bin")
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    job = json.loads(a.job)
    from huggingface_hub import hf_hub_download

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    env = environment()
    limit, mode = int(job.get("limit") or 0), job["mode"]
    task = None if job["task"] == "speed" else TASKS[job["task"]](job)
    files = json.loads(job["files"])
    ok = True
    for f in files:
        t_start = time.time()
        q = f["quant"]
        slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{job['task']}_{job['id']}_{q}_{mode}_{job['shard']}_{env['machine_id']}")
        try:
            path = retry(lambda: hf_hub_download(job["repo"], f["file"], revision=job["revision"], token=TOKEN))
            digest = sha256(path)
            if f.get("sha256") and len(f["sha256"]) == 64 and digest != f["sha256"]:
                raise RuntimeError(f"sha256 mismatch for {f['file']}: {digest} vs Hub {f['sha256']}")
            if task is None:
                rows, extra = run_speed(job, path, a.bin, limit), {"settings": {"repeats": 1 if limit else 3,
                                                                              "warmup": "1 (llama-bench default)",
                                                                              "threads": os.cpu_count()}}
                build, tmpl = rows[0]["build"] if rows else "", ""
            else:
                idx = shard(task.items(), job["shard"], limit)
                with Server(a.bin, path, task.ctx(), task.parallel, out / f"{slug}.server.log") as srv:
                    build, tmpl = srv.props.get("build_info", ""), srv.template_hash()
                    rows = task.run(srv, job, mode, idx)
                extra = {"settings": task.settings, "dataset": task.data}
            rec = {"task": job["task"], "id": job["id"], "model_id": job["model_id"],
                   "base_revision": job.get("base_revision", ""), "repo": job["repo"], "revision": job["revision"],
                   "file": f["file"], "file_size": f.get("size") or os.path.getsize(path), "file_sha256": digest,
                   "quant": q, "mode": mode, "think": job["think"], "shard": job["shard"], "limit": limit,
                   "llama_build": build, "chat_template_sha": tmpl, "env": env, **extra,
                   "date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                   "wall_s": round(time.time() - t_start, 1), "n": len(rows), "rows": rows}
            (out / f"{slug}.json").write_text(json.dumps(rec))
            summ = sum((r.get("score") or 0) for r in rows) / max(1, len(rows))
            print(f"QEVAL_DONE {slug} n={len(rows)} mean={summ:.4f} wall={rec['wall_s']}s", flush=True)
        except Exception as e:  # noqa: BLE001 - keep the other quants of the job
            ok = False
            print(f"::error::{slug}: {type(e).__name__}: {str(e)[:400]}", flush=True)
        finally:
            try:  # free the runner disk before the next quant (BF16 4B = 8 GB)
                cache = Path(path).resolve() if "path" in locals() else None
                if cache and cache.exists():
                    cache.unlink()
            except Exception:  # noqa: BLE001
                pass
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
