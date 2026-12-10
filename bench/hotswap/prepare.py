"""Download the inputs for the cross-modal session benchmark (XSB) on a GitHub runner.

    python -m bench.hotswap.prepare --out xsb_assets [--n-coco 24 --n-audio 12 --n-doc 10]

COCO val2017 photos with 1-3 large objects (categories kept for checks), LibriSpeech test-clean
utterances of 6-18 s (transcripts kept), DocVQA validation pages with questions and answers.
Seeds fixed. Writes <out>/assets.json.
"""
from __future__ import annotations

import argparse
import json
import random
import shutil
import zipfile
from pathlib import Path

from quality.prepare import COCO_ANN, COCO_IMG, fetch, librispeech_index


def prep_coco(out: Path, n: int, seed: int = 7) -> list[dict]:
    z = zipfile.ZipFile(fetch(COCO_ANN, "coco_annotations_trainval2017.zip"))
    ann = json.loads(z.read("annotations/instances_val2017.json"))
    cats = {c["id"]: c["name"] for c in ann["categories"]}
    by_img: dict[int, list] = {}
    for a in ann["annotations"]:
        by_img.setdefault(a["image_id"], []).append(a)
    imgs = {i["id"]: i for i in ann["images"]}
    good = []
    for iid, al in by_img.items():
        im = imgs[iid]
        big = [a for a in al if not a["iscrowd"] and a["area"] >= 0.08 * im["width"] * im["height"]]
        names = sorted({cats[a["category_id"]] for a in big})
        if 1 <= len(names) <= 3 and len({cats[a["category_id"]] for a in al}) <= 5:
            good.append((iid, names, sorted({cats[a["category_id"]] for a in al})))
    good.sort()
    random.Random(seed).shuffle(good)
    d = out / "coco"
    d.mkdir(parents=True, exist_ok=True)
    items = []
    for iid, names, allc in good[:n]:
        im = imgs[iid]
        p = d / im["file_name"]
        if not p.exists():
            shutil.copy(fetch(COCO_IMG.format(iid), f"coco_{im['file_name']}"), p)
        items.append({"id": f"coco:{iid}", "path": str(p.relative_to(out)), "main": names, "all": allc})
    absent_pool = sorted(set(cats.values()))
    for it in items:
        rng = random.Random(it["id"])
        it["absent"] = rng.choice([c for c in absent_pool if c not in it["all"]])
    return items


def prep_audio(out: Path, n: int, seed: int = 7) -> list[dict]:
    import soundfile as sf
    tf, idx = librispeech_index()
    d = out / "audio"
    d.mkdir(parents=True, exist_ok=True)
    uids = sorted(idx)
    random.Random(seed).shuffle(uids)
    items = []
    for u in uids:
        if len(items) >= n:
            break
        m, text = idx[u]
        p = d / f"{u}.flac"
        p.write_bytes(tf.extractfile(m).read())
        dur = sf.info(str(p)).duration
        if not 6.0 <= dur <= 18.0:
            p.unlink()
            continue
        items.append({"id": f"ls:{u}", "path": str(p.relative_to(out)), "text": text.lower(), "dur_s": round(dur, 1)})
    return items


def prep_docs(out: Path, n: int) -> list[dict]:
    from datasets import Image, load_dataset
    ds = load_dataset("lmms-lab/DocVQA", "DocVQA", split="validation", streaming=True).cast_column("image", Image(decode=False))
    d = out / "docs"
    d.mkdir(parents=True, exist_ok=True)
    items = []
    for i, r in enumerate(ds):
        if len(items) >= n:
            break
        if i % 7:                       # spread over the split instead of the first pages
            continue
        ans = [a for a in r["answers"] if a]
        if not ans or max(len(a) for a in ans) > 40:
            continue
        p = d / f"docvqa_{r['questionId']}.png"
        p.write_bytes(r["image"]["bytes"])
        items.append({"id": f"docvqa:{r['questionId']}", "path": str(p.relative_to(out)),
                      "question": r["question"], "answers": ans})
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("xsb_assets"))
    ap.add_argument("--n-coco", type=int, default=24)
    ap.add_argument("--n-audio", type=int, default=12)
    ap.add_argument("--n-doc", type=int, default=10)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    assets = {"coco": prep_coco(a.out, a.n_coco), "audio": prep_audio(a.out, a.n_audio)}
    try:
        assets["docs"] = prep_docs(a.out, a.n_doc)
    except Exception as e:  # noqa: BLE001 - DocVQA is optional (T6 is skipped without it)
        print(f"DocVQA unavailable: {e}")
        assets["docs"] = []
    assets["licenses"] = {"coco": "annotations CC BY 4.0; images under Flickr terms, evaluation only, not redistributed",
                          "audio": "LibriSpeech CC BY 4.0", "docs": "DocVQA (lmms-lab mirror), evaluation only"}
    (a.out / "assets.json").write_text(json.dumps(assets, indent=1))
    print({k: len(v) for k, v in assets.items() if isinstance(v, list)}, flush=True)


if __name__ == "__main__":
    import os
    import sys
    main()
    sys.stdout.flush()
    os._exit(0)   # streaming datasets leaves a thread that aborts at interpreter shutdown (seen on the runner)
