"""Embedding retrieval quality for one GGUF (nDCG@10 on a SciFact subset). Used by llm_bench.py
for task=embed so every quant gets a quality row next to its speed rows."""
from __future__ import annotations

import json
import math
import random
import subprocess
import tempfile
from pathlib import Path

SEP = "<#atlas#>"


def load_scifact(repo: str, corpus_size: int, max_chars: int):
    from huggingface_hub import HfApi, hf_hub_download

    from lib.common import hf_retry

    files = hf_retry(HfApi().list_repo_files, repo, repo_type="dataset")
    pick = lambda pat: next(f for f in files if pat in f)  # noqa: E731
    corpus_f = pick("corpus.jsonl")
    queries_f = pick("queries.jsonl")
    qrels_f = next(f for f in files if "qrels" in f and "test" in f)
    dl = lambda f: Path(hf_hub_download(repo, f, repo_type="dataset"))  # noqa: E731
    import gzip

    def read_jsonl(p: Path):
        op = gzip.open if p.suffix == ".gz" else open
        with op(p, "rt") as fh:
            return [json.loads(l) for l in fh if l.strip()]

    corpus = {str(d["_id"]): (d.get("title", "") + ". " + d.get("text", ""))[:max_chars] for d in read_jsonl(dl(corpus_f))}
    queries = {str(q["_id"]): q["text"] for q in read_jsonl(dl(queries_f))}
    qrels: dict[str, set[str]] = {}
    qp = dl(qrels_f)
    if ".jsonl" in qp.name:  # mteb/scifact ships qrels as JSON lines: {"query-id", "corpus-id", "score"}
        triples = [(str(r["query-id"]), str(r["corpus-id"]), r["score"]) for r in read_jsonl(qp)]
    else:  # BEIR TSV with an optional header row
        lines = qp.read_text().splitlines()
        rows = lines[1:] if lines and not lines[0].split()[-1].isdigit() else lines
        triples = [(p[0], p[-2], p[-1]) for p in ((l.split("\t") if "\t" in l else l.split()) for l in rows)]
    for qid, did, score in triples:
        if int(float(score)) > 0 and did in corpus and qid in queries:
            qrels.setdefault(qid, set()).add(did)
    rel_docs = sorted({d for ds in qrels.values() for d in ds})
    rest = sorted(set(corpus) - set(rel_docs))
    random.Random(0).shuffle(rest)
    docs = rel_docs + rest[: max(0, corpus_size - len(rel_docs))]
    return {d: corpus[d] for d in docs}, {q: queries[q] for q in qrels}, qrels


def embed(exe: str, gguf: Path, texts: list[str], threads: int) -> list[list[float]]:
    out = []
    for i in range(0, len(texts), 64):
        chunk = [t.replace("\n", " ").replace(SEP, " ") for t in texts[i:i + 64]]
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
            fh.write(SEP.join(chunk))
        r = subprocess.run([exe, "-m", str(gguf), "-f", fh.name, "--embd-separator", SEP,
                            "--embd-output-format", "json", "--embd-normalize", "2",
                            "-c", "8192", "-b", "8192", "-ub", "8192", "-t", str(threads)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-400:])
        data = json.loads(r.stdout[r.stdout.index("{"):])
        out += [d["embedding"] for d in sorted(data["data"], key=lambda d: d["index"])]
    return out


def ndcg10(qembs, dembs, qids, dids, qrels) -> float:
    import numpy as np

    Q, D = np.asarray(qembs, dtype=np.float32), np.asarray(dembs, dtype=np.float32)
    sims = Q @ D.T
    scores = []
    for i, q in enumerate(qids):
        top = np.argsort(-sims[i])[:10]
        dcg = sum(1 / math.log2(r + 2) for r, j in enumerate(top) if dids[j] in qrels[q])
        idcg = sum(1 / math.log2(r + 2) for r in range(min(10, len(qrels[q]))))
        scores.append(dcg / idcg)
    return 100 * float(np.mean(scores))


def evaluate(exe: str, gguf: Path, model_id: str, cfg: dict, threads: int) -> tuple[float, str]:
    corpus, queries, qrels = load_scifact(cfg["repo"], cfg["corpus_size"], cfg["max_chars"])
    qp, dp = cfg.get("prefixes", {}).get(model_id, ["", ""])
    dids, qids = list(corpus), list(queries)
    dembs = embed(exe, gguf, [dp + corpus[d] for d in dids], threads)
    qembs = embed(exe, gguf, [qp + queries[q] for q in qids], threads)
    return ndcg10(qembs, dembs, qids, dids, qrels), f"SciFact subset: {len(qids)} queries, {len(dids)} docs"
