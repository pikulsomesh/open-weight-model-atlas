"""Reranking quality: nDCG@10 after reranking fixed BM25 top-30 candidates on BEIR SciFact and
NFCorpus test queries (prepare.py rerank). Suite value = unweighted mean of the two datasets.
Documents are "title text", truncated to 512 tokens by each model's tokenizer. CPU fp32 (and
the torch INT8-dynamic variant where the catalog has one).
"""
from __future__ import annotations

import argparse
import json
import math
import random
import time
from pathlib import Path

from quality.common import Result, quant_extra, env_versions, int8_dynamic, load_manifest, torch_setup
from quality.shards import finish, item_shard

QWEN_PREFIX = ("<|im_start|>system\nJudge whether the Document meets the requirements based on the Query and "
               "the Instruct provided. Note that the answer can only be \"yes\" or \"no\".<|im_end|>\n<|im_start|>user\n")
QWEN_SUFFIX = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
CANON = "beir_scifact+nfcorpus;bm25s_top{top_k};ndcg@10;maxlen512"
QWEN_INSTRUCT = "Given a web search query, retrieve relevant passages that answer the query"


def ndcg_at_10(ranked: list[str], qrels: dict[str, int]) -> float:
    """trec_eval ndcg_cut_10 convention: linear gain, log2(rank+1) discount, ideal from all qrels."""
    dcg = sum(qrels.get(d, 0) / math.log2(i + 2) for i, d in enumerate(ranked[:10]))
    ideal = sorted((v for v in qrels.values() if v > 0), reverse=True)[:10]
    idcg = sum(g / math.log2(i + 2) for i, g in enumerate(ideal))
    return dcg / idcg if idcg else 0.0


def suite_value(per_ds: dict[str, list[float]]) -> float:
    return sum(sum(v) / len(v) for v in per_ds.values()) / len(per_ds)


def suite_ci(per_ds: dict[str, list[float]], n_boot: int = 1000, seed: int = 0) -> list[float]:
    """Bootstrap stratified by dataset (queries resampled within each dataset)."""
    rng = random.Random(seed)
    vals = []
    for _ in range(n_boot):
        vals.append(suite_value({k: [v[rng.randrange(len(v))] for _ in v] for k, v in per_ds.items()}))
    vals.sort()
    return [vals[int(0.025 * n_boot)], vals[int(0.975 * n_boot) - 1]]


def doc_text(d: dict) -> str:
    return (d["title"] + " " + d["text"]).strip() if d["title"] else d["text"]


def scorer(handler: str, model_id: str, int8: bool, opts: dict | None = None):
    """Returns fn(query, [doc texts]) -> [scores] (higher = more relevant)."""
    opts = opts or {}
    if handler == "gguf_qwen_reranker":
        from quality.gguf import qwen_reranker

        return qwen_reranker(opts, QWEN_PREFIX, QWEN_SUFFIX, QWEN_INSTRUCT)
    torch = torch_setup()
    dtype = torch.bfloat16 if opts.get("dtype") == "bf16" else torch.float32
    if handler == "crossencoder":
        from sentence_transformers import CrossEncoder

        ce = CrossEncoder(model_id, max_length=512, device="cpu", trust_remote_code=True)
        # f16/bf16 checkpoints load in their stored dtype; half precision on a CPU without native
        # support is ~10x slower (gte-multilingual timed out at 6 h), so score in FP32 like the others
        if next(ce.model.parameters()).dtype != torch.float32:
            ce.model.float()
        if int8:
            int8_dynamic(ce.model)
        return lambda q, docs: [float(x) for x in ce.predict([(q, d) for d in docs], batch_size=16,
                                                              show_progress_bar=False)]
    if handler == "qwen3_reranker":
        from transformers import AutoModelForCausalLM, AutoTokenizer

        tok = AutoTokenizer.from_pretrained(model_id, padding_side="left")
        m = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=dtype).eval()
        if int8:
            m = int8_dynamic(m)
        yes, no = tok.convert_tokens_to_ids("yes"), tok.convert_tokens_to_ids("no")
        pre, suf = tok.encode(QWEN_PREFIX, add_special_tokens=False), tok.encode(QWEN_SUFFIX, add_special_tokens=False)

        def run(q, docs):
            out = []
            for i in range(0, len(docs), 8):
                body = [f"<Instruct>: {QWEN_INSTRUCT}\n<Query>: {q}\n<Document>: {d}" for d in docs[i:i + 8]]
                enc = tok(body, padding=False, truncation=True, max_length=512 - len(pre) - len(suf),
                          add_special_tokens=False, return_attention_mask=False)
                ids = [pre + x + suf for x in enc["input_ids"]]
                batch = tok.pad({"input_ids": ids}, padding=True, return_tensors="pt")
                with torch.inference_mode():
                    logits = m(**batch).logits[:, -1, :]
                pair = torch.stack([logits[:, no], logits[:, yes]], dim=1).float().log_softmax(dim=1)
                out += pair[:, 1].exp().tolist()
            return out
        return run
    if handler == "mxbai_v2":
        from mxbai_rerank import MxbaiRerankV2

        m = MxbaiRerankV2(model_id, device="cpu", torch_dtype=torch.float32, max_length=512)

        def run(q, docs):
            # small batches: the 1.5B model's full-vocabulary logits for 30 x 512-token pairs ran a
            # 16 GB runner out of memory (exit 137, job 145591009079)
            try:
                r = m.rank(q, docs, return_documents=False, top_k=len(docs), batch_size=4)
            except TypeError:  # older mxbai-rerank without batch_size
                r = m.rank(q, docs, return_documents=False, top_k=len(docs))
            s = [0.0] * len(docs)
            for x in r:
                s[x.index] = float(x.score)
            return s
        return run
    if handler == "jina_listwise":
        from transformers import AutoModel

        m = AutoModel.from_pretrained(model_id, trust_remote_code=True, torch_dtype=torch.float32).eval()

        def run(q, docs):
            with torch.inference_mode():
                r = m.rerank(q, docs)
            s = [0.0] * len(docs)
            for x in r:
                s[x["index"]] = float(x["relevance_score"])
            return s
        return run
    if handler == "bge_llm":
        # BAAI bge-reranker-v2-gemma recipe (FlagEmbedding LLM reranker): score = logit of "Yes".
        from transformers import AutoModelForCausalLM, AutoTokenizer

        tok = AutoTokenizer.from_pretrained(model_id)
        m = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=dtype).eval()
        prompt = ("Given a query A and a passage B, determine whether the passage contains an answer to the query by "
                  "providing a prediction of either 'Yes' or 'No'.")
        yes = tok("Yes", add_special_tokens=False)["input_ids"][0]
        sep = tok("\n", add_special_tokens=False)["input_ids"]
        p_ids = tok(prompt, add_special_tokens=False)["input_ids"]

        def run(q, docs):
            out = []
            q_ids = tok(f"A: {q}", add_special_tokens=False, max_length=128, truncation=True)["input_ids"]
            for i in range(0, len(docs), 4):
                ids = []
                for d in docs[i:i + 4]:
                    d_ids = tok(f"B: {d}", add_special_tokens=False, max_length=384, truncation=True)["input_ids"]
                    ids.append([tok.bos_token_id] + q_ids + sep + d_ids + sep + p_ids)
                batch = tok.pad({"input_ids": ids}, padding=True, return_tensors="pt")
                with torch.inference_mode():
                    lg = m(**batch).logits
                last = batch["attention_mask"].sum(1) - 1 if tok.padding_side == "right" else torch.full((len(ids),), lg.shape[1] - 1)
                out += lg[torch.arange(len(ids)), last, yes].float().tolist()
            return out
        return run
    raise ValueError(f"unknown handler {handler}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--handler", required=True)
    ap.add_argument("--data", default="qdata")
    ap.add_argument("--out", required=True)
    ap.add_argument("--variants", default="original")
    ap.add_argument("--record-ids", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--opts", default="{}")
    ap.add_argument("--item-shard", default="", help="k/n: score only every n-th query from k-1")
    a = ap.parse_args()
    opts, shard = json.loads(a.opts), item_shard(a.item_shard)
    d = Path(a.data) / "rerank"
    man = load_manifest(d)
    canon = CANON.format(**man["spec"])
    data = {ds: json.loads((d / f"{ds}.json").read_text()) for ds in man["spec"]["datasets"]}
    res = Result(a.out, "rerank", a.model_id)
    res.data["env"] = env_versions(["torch", "transformers", "sentence-transformers", "mxbai-rerank"])
    # BM25 first-stage anchor (identical for every job; kept for the paper's baseline line).
    bm = {ds: [ndcg_at_10(q["candidates"], q["qrels"]) for q in v["queries"][: a.limit or None]]
          for ds, v in data.items()}
    res.anchor(name="bm25s_first_stage", metric="rerank_ndcg10", value=suite_value(bm), ci95=suite_ci(bm),
               per_dataset={k: sum(v) / len(v) for k, v in bm.items()})
    variants = a.variants.split(",")
    rids = a.record_ids.split(",") if a.record_ids else [f"{a.model_id}::{v}" for v in variants]
    for v, rid in zip(variants, rids):
        try:
            t0 = time.time()
            fn = scorer(a.handler, a.model_id, v == "int8dyn", opts)
            load_s, t1, per_ds, items, idx = time.time() - t0, time.time(), {}, [], -1
            for ds, blob in data.items():
                per_ds[ds] = []
                for k, q in enumerate(blob["queries"][: a.limit or None]):
                    idx += 1
                    if idx % shard[1] != shard[0] - 1:
                        continue
                    s = fn(q["text"], [doc_text(blob["docs"][c]) for c in q["candidates"]])
                    order = sorted(range(len(s)), key=lambda i: (-s[i], i))
                    nd = ndcg_at_10([q["candidates"][i] for i in order], q["qrels"])
                    per_ds[ds].append(nd)
                    items.append({"ds": ds, "id": q["id"], "idx": idx, "ndcg10": nd})
                    if len(per_ds[ds]) % 50 == 1:
                        print(f"[{v}] {ds} {k}/{len(blob['queries'])} mean={sum(per_ds[ds]) / len(per_ds[ds]):.4f}",
                              flush=True)
            prec = "int8dyn" if v == "int8dyn" else opts.get("precision") or opts.get("dtype", "fp32")
            row = dict(
                    model_id=a.model_id, metric="rerank_ndcg10", unit="ndcg",
                    higher_is_better=True, settings=f"{canon};{prec}" + (f";limit={a.limit}" if a.limit else ""),
                    record_id=rid, precision=prec,
                    extra={"handler": a.handler, **({} if shard[1] > 1 else {"per_dataset": {k: round(sum(x) / len(x), 5) for k, x in per_ds.items()}}),
                           "load_s": round(load_s, 1), "eval_wall_s": round(time.time() - t1, 1)} | quant_extra(fn, prec))
            finish(res, agg="suite_ndcg", per_item=items, n_total=idx + 1, shard=shard, row=row)
            getattr(fn, "close", lambda: None)()
            del fn
        except Exception as e:  # noqa: BLE001
            res.error(f"{a.model_id}:{v}", e)
    return 0 if res.data["rows"] or res.data.get("partials") else 1


if __name__ == "__main__":
    raise SystemExit(main())
