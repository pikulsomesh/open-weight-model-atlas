"""Build the fixed evaluation subsets once per run, from the datasets' official download
locations, and write <out>/<kind>/manifest.json (+ files). Eval jobs only read these
directories, so every model in a run sees byte-identical inputs (sha256 in the manifest).

  python -m quality.prepare asr      --out qdata   # LibriSpeech test-clean, 500 utterances
  python -m quality.prepare tts      --out qdata   # 100 LibriSpeech test-clean sentences + 1 reference voice
  python -m quality.prepare rerank   --out qdata   # BEIR SciFact + NFCorpus, BM25 top-30 candidates
  python -m quality.prepare seg_ade  --out qdata   # ADE20K (SceneParsing) val, 500 images
  python -m quality.prepare seg_coco --out qdata   # COCO val2017, 500 instances (GT box + mask)
  python -m quality.prepare t2i      --out qdata   # PartiPrompts, 32 prompts stratified by category
  python -m quality.prepare clone    --out qdata   # 40 LibriSpeech test-clean targets + same-speaker prompts
  python -m quality.prepare music    --out qdata   # 32 MusicCaps captions (AudioSet eval split)
  python -m quality.prepare edit     --out qdata   # 32 MagicBrush dev first-turn edits (source, instruction, target)

Sizes (n) and seeds are part of the protocol (docs/project-knowledge/08_quality_protocol.md);
changing them changes the canonical settings string, so old and new rows are never mixed.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import random
import re
import shutil
import tarfile
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

from quality.common import seeded_sample, sha256_file, today

UA = {"User-Agent": "open-weight-model-atlas-quality/0.1"}
CACHE = Path.home() / ".cache" / "atlas-quality-dl"

SPEC = {
    "asr": {"n": 500, "seed": 0},
    "tts": {"n": 100, "seed": 1, "min_words": 6, "max_words": 20},
    "rerank": {"datasets": ["scifact", "nfcorpus"], "top_k": 30, "split": "test"},
    "seg_ade": {"n": 500, "seed": 0},
    "seg_coco": {"n": 500, "seed": 0, "min_area": 32 * 32},
    "t2i": {"n": 32, "seed": 0, "min_words": 5},
    # voice cloning (cross-sentence, as in the VALL-E / F5-TTS LibriSpeech test-clean protocol):
    # each target sentence is spoken in the voice of a 3-8 s prompt by the same speaker
    "music": {"n": 32, "seed": 0, "min_words": 8, "max_words": 60, "seconds": 10},
    "edit": {"n": 32, "seed": 0},
    "clone": {"n": 40, "seed": 2, "min_words": 6, "max_words": 20, "prompt_s": [3.0, 8.0]},
}

LIBRISPEECH = ["https://www.openslr.org/resources/12/test-clean.tar.gz",
               "https://us.openslr.org/resources/12/test-clean.tar.gz",
               "https://openslr.trmal.net/resources/12/test-clean.tar.gz"]
BEIR = "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/{}.zip"
ADE = "http://data.csail.mit.edu/places/ADEchallenge/ADEChallengeData2016.zip"
COCO_ANN = "http://images.cocodataset.org/annotations/annotations_trainval2017.zip"
COCO_IMG = "http://images.cocodataset.org/val2017/{:012d}.jpg"
PARTI = "https://raw.githubusercontent.com/google-research/parti/main/PartiPrompts.tsv"


def fetch(urls: str | list[str], name: str | None = None) -> Path:
    urls = [urls] if isinstance(urls, str) else urls
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / (name or urls[0].rsplit("/", 1)[-1])
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    last = None
    for u in urls:
        try:
            print(f"download {u}", flush=True)
            req = urllib.request.Request(u, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r, open(dest.with_suffix(".part"), "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            dest.with_suffix(".part").replace(dest)
            return dest
        except Exception as e:  # noqa: BLE001 - try the next mirror
            print(f"  failed: {e}", flush=True)
            last = e
    raise RuntimeError(f"all mirrors failed for {name or urls[0]}: {last}")


def write_manifest(d: Path, kind: str, payload: dict) -> None:
    files = sorted(p for p in d.rglob("*") if p.is_file() and p.name != "manifest.json")
    payload = {"kind": kind, "prepared": today(), "spec": SPEC[kind], **payload,
               "files_sha256": {str(p.relative_to(d)): sha256_file(p) for p in files}}
    (d / "manifest.json").write_text(json.dumps(payload, indent=1, ensure_ascii=False))
    print(f"{kind}: wrote {d}/manifest.json ({len(files)} files)")


# ------------------------------------------------------------------ LibriSpeech
def librispeech_index() -> tuple[tarfile.TarFile, dict]:
    tgz = fetch(LIBRISPEECH, "librispeech-test-clean.tar.gz")
    tf = tarfile.open(tgz)
    trans, members = {}, {}
    for m in tf.getmembers():
        if m.name.endswith(".trans.txt"):
            for line in tf.extractfile(m).read().decode().splitlines():
                uid, text = line.split(" ", 1)
                trans[uid] = text.strip()
        elif m.name.endswith(".flac"):
            members[Path(m.name).stem] = m
    return tf, {u: (members[u], t) for u, t in trans.items() if u in members}


def prep_asr(out: Path) -> None:
    s = SPEC["asr"]
    tf, idx = librispeech_index()
    d = out / "asr"
    (d / "audio").mkdir(parents=True, exist_ok=True)
    pick = seeded_sample(list(idx), s["n"], s["seed"])
    items = []
    for uid in pick:
        m, text = idx[uid]
        (d / "audio" / f"{uid}.flac").write_bytes(tf.extractfile(m).read())
        items.append({"id": uid, "audio": f"audio/{uid}.flac", "text": text, "speaker": uid.split("-")[0]})
    write_manifest(d, "asr", {"dataset": "LibriSpeech test-clean", "license": "CC BY 4.0",
                              "source_url": LIBRISPEECH[0], "population": len(idx), "items": items})


def prep_tts(out: Path) -> None:
    import soundfile as sf

    s = SPEC["tts"]
    tf, idx = librispeech_index()
    d = out / "tts"
    (d / "human").mkdir(parents=True, exist_ok=True)
    ok = [u for u, (_, t) in idx.items() if s["min_words"] <= len(t.split()) <= s["max_words"]]
    pick = seeded_sample(ok, s["n"], s["seed"])
    used_spk = {u.split("-")[0] for u in pick}
    # Reference voice for zero-shot cloning models: the first (sorted) 6-12 s utterance of a
    # speaker not in the sentence set.
    ref = None
    for u in sorted(idx):
        if u.split("-")[0] in used_spk:
            continue
        data, sr = sf.read(io.BytesIO(tf.extractfile(idx[u][0]).read()))
        if 6.0 <= len(data) / sr <= 12.0:
            ref = u
            sf.write(d / "reference_voice.wav", data, sr)
            break
    items = []
    for uid in pick:
        m, text = idx[uid]
        (d / "human" / f"{uid}.flac").write_bytes(tf.extractfile(m).read())
        items.append({"id": uid, "text": text, "human_audio": f"human/{uid}.flac"})
    write_manifest(d, "tts", {"dataset": "LibriSpeech test-clean transcripts (sentences) and recordings (human anchor)",
                              "license": "CC BY 4.0", "source_url": LIBRISPEECH[0],
                              "reference_voice": {"id": ref, "audio": "reference_voice.wav",
                                                  "text": idx[ref][1] if ref else None},
                              "items": items})


# ------------------------------------------------------------------ BEIR reranking
def prep_rerank(out: Path) -> None:
    import bm25s
    import Stemmer

    s = SPEC["rerank"]
    d = out / "rerank"
    d.mkdir(parents=True, exist_ok=True)
    meta = {}
    for ds in s["datasets"]:
        z = zipfile.ZipFile(fetch(BEIR.format(ds), f"beir-{ds}.zip"))
        names = z.namelist()
        rd = lambda suffix: z.read(next(n for n in names if n.endswith(suffix))).decode()  # noqa: E731
        corpus = [json.loads(l) for l in rd("corpus.jsonl").splitlines() if l.strip()]
        queries = {q["_id"]: q["text"] for q in (json.loads(l) for l in rd("queries.jsonl").splitlines() if l.strip())}
        qrels = defaultdict(dict)
        for row in csv.DictReader(io.StringIO(rd(f"qrels/{s['split']}.tsv")), delimiter="\t"):
            qrels[row["query-id"]][row["corpus-id"]] = int(row["score"])
        qids = sorted(q for q in qrels if q in queries and any(v > 0 for v in qrels[q].values()))
        texts = [((c.get("title") or "") + " " + (c.get("text") or "")).strip() for c in corpus]
        stem = Stemmer.Stemmer("english")
        retr = bm25s.BM25()  # Lucene-style defaults k1=1.5, b=0.75
        retr.index(bm25s.tokenize(texts, stopwords="en", stemmer=stem, show_progress=False), show_progress=False)
        res, scores = retr.retrieve(bm25s.tokenize([queries[q] for q in qids], stopwords="en", stemmer=stem,
                                                   show_progress=False), k=s["top_k"], show_progress=False)
        need, qout = set(), []
        for qi, q in enumerate(qids):
            cands = [corpus[int(j)]["_id"] for j in res[qi]]
            need.update(cands)
            qout.append({"id": q, "text": queries[q], "candidates": cands,
                         "bm25": [round(float(x), 4) for x in scores[qi]], "qrels": qrels[q]})
        docs = {c["_id"]: {"title": c.get("title") or "", "text": c.get("text") or ""} for c in corpus if c["_id"] in need}
        (d / f"{ds}.json").write_text(json.dumps({"queries": qout, "docs": docs}, ensure_ascii=False))
        meta[ds] = {"n_queries": len(qout), "n_docs_corpus": len(corpus), "n_candidate_docs": len(docs),
                    "source_url": BEIR.format(ds)}
        print(f"rerank: {ds}: {len(qout)} queries, {len(docs)} candidate docs")
    write_manifest(d, "rerank", {"dataset": "BEIR (SciFact, NFCorpus) test qrels; BM25 via bm25s, English stemmer + stopwords",
                                 "license": "SciFact CC BY-NC 2.0; NFCorpus research use (evaluation only, not redistributed)",
                                 "datasets": meta})


# ------------------------------------------------------------------ ADE20K
def prep_seg_ade(out: Path) -> None:
    s = SPEC["seg_ade"]
    z = zipfile.ZipFile(fetch(ADE, "ADEChallengeData2016.zip"))
    imgs = {Path(n).stem: n for n in z.namelist() if re.search(r"images/validation/.*\.jpg$", n)}
    anns = {Path(n).stem: n for n in z.namelist() if re.search(r"annotations/validation/.*\.png$", n)}
    keys = [k for k in imgs if k in anns]
    pick = seeded_sample(keys, s["n"], s["seed"])
    d = out / "seg_ade"
    (d / "images").mkdir(parents=True, exist_ok=True)
    (d / "labels").mkdir(parents=True, exist_ok=True)
    for k in pick:
        (d / "images" / f"{k}.jpg").write_bytes(z.read(imgs[k]))
        (d / "labels" / f"{k}.png").write_bytes(z.read(anns[k]))
    write_manifest(d, "seg_ade", {"dataset": "ADE20K SceneParsing (ADEChallengeData2016) validation, 150 classes",
                                  "license": "images: research use per MIT CSAIL terms (evaluation only, not redistributed)",
                                  "source_url": ADE, "population": len(keys),
                                  "label_note": "PNG value 0 = other/ignored, 1..150 = classes",
                                  "items": [{"id": k, "image": f"images/{k}.jpg", "label": f"labels/{k}.png"} for k in pick]})


# ------------------------------------------------------------------ COCO box prompts
def prep_seg_coco(out: Path) -> None:
    s = SPEC["seg_coco"]
    z = zipfile.ZipFile(fetch(COCO_ANN, "coco_annotations_trainval2017.zip"))
    ann = json.loads(z.read("annotations/instances_val2017.json"))
    imgs = {i["id"]: i for i in ann["images"]}
    good = {str(a["id"]): a for a in ann["annotations"]
            if not a["iscrowd"] and a["area"] >= s["min_area"] and isinstance(a["segmentation"], list)}
    pick = seeded_sample(list(good), s["n"], s["seed"])
    d = out / "seg_coco"
    (d / "images").mkdir(parents=True, exist_ok=True)
    items, cats = [], {c["id"]: c["name"] for c in ann["categories"]}
    for aid in pick:
        a = good[aid]
        im = imgs[a["image_id"]]
        p = d / "images" / im["file_name"]
        if not p.exists():
            shutil.copy(fetch(COCO_IMG.format(im["id"]), f"coco_{im['file_name']}"), p)
        x, y, w, h = a["bbox"]
        items.append({"id": aid, "image": f"images/{im['file_name']}", "height": im["height"], "width": im["width"],
                      "box_xyxy": [x, y, x + w, y + h], "segmentation": a["segmentation"],
                      "category": cats[a["category_id"]], "area": a["area"]})
    write_manifest(d, "seg_coco", {"dataset": "COCO val2017 instances (non-crowd, area >= 32^2 px)",
                                   "license": "annotations CC BY 4.0; images Flickr terms (evaluation only, not redistributed)",
                                   "source_url": COCO_ANN, "population": len(good), "items": items})


# ------------------------------------------------------------------ PartiPrompts
def prep_t2i(out: Path) -> None:
    s = SPEC["t2i"]
    rows = list(csv.DictReader(io.StringIO(fetch(PARTI, "PartiPrompts.tsv").read_text()), delimiter="\t"))
    by_cat = defaultdict(list)
    for i, r in enumerate(rows):
        if len(r["Prompt"].split()) >= s["min_words"]:  # one-word prompts ("hate") make CLIPScore meaningless
            by_cat[r["Category"]].append((f"p{i:04d}", r))
    rng = random.Random(s["seed"])
    for c in by_cat:
        rng.shuffle(by_cat[c])
    pick, cats = [], sorted(by_cat)
    while len(pick) < s["n"]:  # round-robin over categories -> stratified
        for c in cats:
            if by_cat[c] and len(pick) < s["n"]:
                pick.append(by_cat[c].pop())
    d = out / "t2i"
    d.mkdir(parents=True, exist_ok=True)
    items = [{"id": pid, "prompt": r["Prompt"], "category": r["Category"], "challenge": r["Challenge"],
              "seed": 1000 + k} for k, (pid, r) in enumerate(sorted(pick))]
    write_manifest(d, "t2i", {"dataset": "PartiPrompts (P2)", "license": "Apache-2.0", "source_url": PARTI,
                              "population": len(rows), "items": items})


def prep_clone(out: Path) -> None:
    import soundfile as sf

    s = SPEC["clone"]
    tf, idx = librispeech_index()
    d = out / "clone"
    (d / "prompt").mkdir(parents=True, exist_ok=True)
    (d / "human").mkdir(parents=True, exist_ok=True)
    by_spk = defaultdict(list)
    for u in sorted(idx):
        by_spk[u.split("-")[0]].append(u)
    ok = [u for u, (_, t) in idx.items() if s["min_words"] <= len(t.split()) <= s["max_words"]]
    lo, hi = s["prompt_s"]
    items = []
    order = sorted(ok)
    random.Random(s["seed"]).shuffle(order)
    for uid in order:  # seeded order; keep the first n targets that have a prompt
        if len(items) == s["n"]:
            break
        prompt = None
        for p in by_spk[uid.split("-")[0]]:  # first (sorted) other utterance of the speaker in range
            if p == uid:
                continue
            data, sr = sf.read(io.BytesIO(tf.extractfile(idx[p][0]).read()))
            if lo <= len(data) / sr <= hi:
                prompt = p
                sf.write(d / "prompt" / f"{p}.wav", data, sr)
                break
        if not prompt:
            continue
        m, text = idx[uid]
        (d / "human" / f"{uid}.flac").write_bytes(tf.extractfile(m).read())
        items.append({"id": uid, "text": text, "speaker": uid.split("-")[0], "human_audio": f"human/{uid}.flac",
                      "prompt_id": prompt, "prompt_audio": f"prompt/{prompt}.wav", "prompt_text": idx[prompt][1]})
    items.sort(key=lambda x: x["id"])
    write_manifest(d, "clone", {"dataset": "LibriSpeech test-clean: target sentences and same-speaker prompts",
                                "license": "CC BY 4.0", "source_url": LIBRISPEECH[0], "items": items})


def _hf_file(repo: str, filename: str) -> Path:
    from huggingface_hub import hf_hub_download

    return Path(hf_hub_download(repo_id=repo, filename=filename, repo_type="dataset"))


def prep_music(out: Path) -> None:
    """Captions only (the MusicCaps audio is on YouTube); generated clips are scored against the text."""
    s = SPEC["music"]
    rows = list(csv.DictReader(open(_hf_file("google/MusicCaps", "musiccaps-public.csv"), encoding="utf-8")))
    ok = {r["ytid"]: r for r in rows if r.get("is_audioset_eval") in ("True", "true", "1")
          and s["min_words"] <= len(r["caption"].split()) <= s["max_words"]}
    pick = seeded_sample(list(ok), s["n"], s["seed"])
    d = out / "music"
    d.mkdir(parents=True, exist_ok=True)
    items = [{"id": y, "prompt": ok[y]["caption"].strip(), "seed": 1000 + k} for k, y in enumerate(pick)]
    write_manifest(d, "music", {"dataset": "MusicCaps captions (AudioSet eval split)", "license": "CC BY-SA 4.0",
                                "source_url": "https://huggingface.co/datasets/google/MusicCaps",
                                "population": len(ok), "items": items})


def prep_edit(out: Path) -> None:
    """MagicBrush dev split, first turn of each session: source image, instruction, ground-truth target."""
    import pandas as pd
    from huggingface_hub import HfFileSystem

    s = SPEC["edit"]
    fs = HfFileSystem()
    files = sorted(f for f in fs.glob("datasets/osunlp/MagicBrush/**/*.parquet") if "dev" in f.rsplit("/", 1)[-1])
    if not files:
        raise RuntimeError("MagicBrush dev parquet not found")
    df = pd.concat([pd.read_parquet(fs.open(f, "rb")) for f in files], ignore_index=True)
    df = df[df["turn_index"].astype(int) == 1]
    keys = {f"{r.img_id}": i for i, r in enumerate(df.itertuples())}
    pick = seeded_sample(list(keys), s["n"], s["seed"])
    d = out / "edit"
    (d / "img").mkdir(parents=True, exist_ok=True)
    items = []
    for k in pick:
        r = df.iloc[keys[k]]
        for col, name in (("source_img", "src"), ("target_img", "tgt")):
            v = r[col]
            (d / "img" / f"{k}_{name}.png").write_bytes(v["bytes"] if isinstance(v, dict) else v)
        items.append({"id": k, "instruction": str(r["instruction"]).strip(), "source": f"img/{k}_src.png",
                      "target": f"img/{k}_tgt.png"})
    write_manifest(d, "edit", {"dataset": "MagicBrush dev (turn 1)", "license": "CC BY 4.0",
                               "source_url": "https://huggingface.co/datasets/osunlp/MagicBrush",
                               "population": len(keys), "items": items})


PREP = {"music": prep_music, "edit": prep_edit, "clone": prep_clone, "asr": prep_asr, "tts": prep_tts, "rerank": prep_rerank, "seg_ade": prep_seg_ade,
        "seg_coco": prep_seg_coco, "t2i": prep_t2i}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=sorted(PREP))
    ap.add_argument("--out", default="qdata")
    a = ap.parse_args()
    PREP[a.kind](Path(a.out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
