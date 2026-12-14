"""Pairwise Claude judge for Q4_K_M vs Q8_0 responses (Arena-Hard-style verdicts, Message Batches API).

  python judge.py plan     --pairs P/pairs.jsonl.gz --out P   # request list + counts, no API call
  python judge.py estimate --pairs ... --out P                # free count_tokens on a sample -> cost range
  python judge.py submit   --pairs ... --out P --max-usd 60   # PAID: creates one batch, refuses above the cap
  python judge.py collect  --out P                            # polls the batch, writes judgments.jsonl.gz

Bias controls built into the request list:
  * position swap: every differing pair is judged twice, Q8 as A and Q4 as A;
  * self-consistency: a fixed random 15% of pairs get a third, repeated judgment in the A=Q8 order;
  * placebo: identical-response control pairs (the right answer is a tie);
  * length: response lengths are stored with every verdict for the length-controlled model in analyze.py.
The judge never sees model names, quantization labels or the IFEval checker result.
"""
from __future__ import annotations

import argparse
import gzip
import json
import math
import os
import random
import sys
import time
from pathlib import Path

MODEL = os.environ.get("QJUDGE_MODEL", "claude-opus-5-5")
EFFORT = os.environ.get("QJUDGE_EFFORT", "low")
PRICE = {"claude-opus-5-5": (4.0, 20.0), "claude-fable-5-2": (8.0, 40.0), "claude-sonnet-5-5": (2.0, 10.0)}
BATCH_DISCOUNT = 0.5
REPEAT_SHARE = 0.15
SEED = 20261214
MAX_TOKENS = int(os.environ.get("QJUDGE_MAX_TOKENS", "750"))  # hard ceiling: worst case = every call hits it

SYSTEM = """You are an impartial judge. You compare two AI assistant responses to the same user prompt and decide which one is better.

Judge the responses on: (1) whether they follow every instruction and formatting constraint in the prompt, (2) correctness, (3) helpfulness and relevance, (4) clarity. A response that is cut off or degenerates into repetition is worse than a complete one.

Rules:
- The order in which the responses appear must not influence your decision.
- Response length must not influence your decision on its own; longer is not better unless the extra content is needed.
- If the responses are equally good, or differ only in ways that do not matter, give a tie.

Verdict labels: "A>>B" (A is significantly better), "A>B" (A is slightly better), "A=B" (tie, relatively the same), "B>A" (B is slightly better), "B>>A" (B is significantly better).
Give a short rationale (at most 60 words) and then the verdict."""

SCHEMA = {"type": "object",
          "properties": {"rationale": {"type": "string"},
                         "verdict": {"type": "string", "enum": ["A>>B", "A>B", "A=B", "B>A", "B>>A"]}},
          "required": ["rationale", "verdict"], "additionalProperties": False}


def user_msg(prompt: str, a: str, b: str) -> str:
    return (f"<user_prompt>\n{prompt}\n</user_prompt>\n\n"
            f"<response_A>\n{a}\n</response_A>\n\n<response_B>\n{b}\n</response_B>\n\n"
            "Which response is better?")


def load_pairs(path: str) -> list[dict]:
    with gzip.open(path, "rt") as f:
        return [json.loads(l) for l in f]


def requests(pairs: list[dict]) -> list[dict]:
    """custom_id = <index>-<order>-<rep>; order ab = Q8 shown as A, ba = Q4 shown as A."""
    rng = random.Random(SEED)
    diff = [i for i, p in enumerate(pairs) if p["kind"] == "differ"]
    rep = set(rng.sample(diff, round(REPEAT_SHARE * len(diff))))
    out = []
    for i, p in enumerate(pairs):
        orders = [("ab", 0), ("ba", 0)] if p["kind"] == "differ" else [(rng.choice(["ab", "ba"]), 0)]
        if i in rep:
            orders.append(("ab", 1))
        for order, r in orders:
            a, b = (p["q8"], p["q4"]) if order == "ab" else (p["q4"], p["q8"])
            out.append({"custom_id": f"{i}-{order}-{r}",
                        "params": {"model": MODEL, "max_tokens": MAX_TOKENS, "system": SYSTEM,
                                   "output_config": {"effort": EFFORT, "format": {"type": "json_schema", "schema": SCHEMA}},
                                   "messages": [{"role": "user", "content": user_msg(p["prompt"], a, b)}]}})
    return out


def cost(in_tok: float, out_tok: float) -> float:
    pi, po = PRICE[MODEL]
    return BATCH_DISCOUNT * (in_tok * pi + out_tok * po) / 1e6


def cmd_plan(a) -> dict:
    reqs = requests(load_pairs(a.pairs))
    chars = [len(r["params"]["system"]) + len(r["params"]["messages"][0]["content"]) for r in reqs]
    info = {"model": MODEL, "effort": EFFORT, "n_requests": len(reqs), "mean_chars": round(sum(chars) / len(chars)),
            "max_chars": max(chars)}
    print(json.dumps(info))
    return info


def cmd_estimate(a) -> None:
    import anthropic
    client = anthropic.Anthropic()
    reqs = requests(load_pairs(a.pairs))
    rng = random.Random(1)
    sample = rng.sample(reqs, min(a.sample, len(reqs)))
    toks = []
    for r in sample:
        p = r["params"]
        toks.append(client.messages.count_tokens(model=p["model"], system=p["system"], messages=p["messages"]).input_tokens)
    mean_in = sum(toks) / len(toks) + 150  # + structured-output schema overhead (not counted above), generous
    n = len(reqs)
    est = {"model": MODEL, "effort": EFFORT, "batch_discount": BATCH_DISCOUNT, "n_requests": n,
           "sampled": len(toks), "mean_input_tokens": round(mean_in), "total_input_tokens": round(mean_in * n),
           "scenarios_usd": {f"out{o}": round(cost(mean_in * n, o * n), 2) for o in (150, 300, 600, 1000)}}
    Path(a.out, "estimate.json").write_text(json.dumps(est, indent=1))
    print(json.dumps(est, indent=1))


def cmd_submit(a) -> None:
    import anthropic
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request
    est = json.loads(Path(a.out, "estimate.json").read_text())
    worst = round(cost(est["total_input_tokens"], est["n_requests"] * MAX_TOKENS), 2)
    print(f"worst case with max_tokens={MAX_TOKENS}: ${worst}")
    if worst > a.max_usd:
        sys.exit(f"refusing: worst-case estimate ${worst} exceeds --max-usd {a.max_usd}")
    client = anthropic.Anthropic()
    reqs = requests(load_pairs(a.pairs))
    batch = client.messages.batches.create(requests=[Request(custom_id=r["custom_id"], params=MessageCreateParamsNonStreaming(**r["params"])) for r in reqs])
    state = {"batch_id": batch.id, "max_tokens": MAX_TOKENS, "worst_case_usd": worst, "n_requests": len(reqs), "model": MODEL, "effort": EFFORT,
             "submitted_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "max_usd": a.max_usd}
    Path(a.out, "batch_state.json").write_text(json.dumps(state, indent=1))
    print(json.dumps(state))


def cmd_collect(a) -> None:
    import anthropic
    client = anthropic.Anthropic()
    state = json.loads(Path(a.out, "batch_state.json").read_text())
    t0 = time.time()
    while True:
        b = client.messages.batches.retrieve(state["batch_id"])
        print(b.processing_status, b.request_counts, flush=True)
        if b.processing_status == "ended":
            break
        if time.time() - t0 > a.wait_s:
            print("batch still running; rerun collect later")
            return
        time.sleep(60)
    rows, tin, tout = [], 0, 0
    for r in client.messages.batches.results(state["batch_id"]):
        i, order, rep = r.custom_id.split("-")
        row = {"i": int(i), "order": order, "rep": int(rep), "status": r.result.type}
        if r.result.type == "succeeded":
            m = r.result.message
            tin += m.usage.input_tokens
            tout += m.usage.output_tokens
            row.update(stop=m.stop_reason, in_tok=m.usage.input_tokens, out_tok=m.usage.output_tokens)
            txt = next((c.text for c in m.content if c.type == "text"), "")
            try:
                row.update(json.loads(txt))
            except Exception:  # noqa: BLE001 - refusal / truncated output
                row["verdict"] = None
        rows.append(row)
    rows.sort(key=lambda x: (x["i"], x["order"], x["rep"]))
    with gzip.open(Path(a.out, "judgments.jsonl.gz"), "wt") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    state.update(ended=True, input_tokens=tin, output_tokens=tout, cost_usd=round(cost(tin, tout), 2),
                 succeeded=sum(r["status"] == "succeeded" for r in rows), n_results=len(rows))
    Path(a.out, "batch_state.json").write_text(json.dumps(state, indent=1))
    print(json.dumps(state))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "estimate", "submit", "collect"])
    ap.add_argument("--pairs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sample", type=int, default=150)
    ap.add_argument("--max-usd", type=float, default=0.0)
    ap.add_argument("--wait-s", type=int, default=5 * 3600)
    a = ap.parse_args(argv)
    {"plan": cmd_plan, "estimate": cmd_estimate, "submit": cmd_submit, "collect": cmd_collect}[a.cmd](a)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
