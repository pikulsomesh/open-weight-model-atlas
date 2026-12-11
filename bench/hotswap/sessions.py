"""Cross-modal session benchmark (XSB): templates -> sessions.jsonl (docs/hotswap_design.md §6).

    python -m bench.hotswap.sessions --assets xsb_assets --out xsb_assets/sessions.jsonl

Each session is a list of user turns. A turn has the text, optional attachments (asset ids), the
gold routes of its steps, and automatic checks. Facts are planted early and probed later, after
other models have run, so retention across swaps can be measured. Seeds are fixed.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

STYLES = ["watercolor", "pixel-art", "pencil sketch", "oil painting", "3D render"]
SUBJECTS = ["a lighthouse on a rocky cliff", "a red fox in fresh snow", "a steam train crossing a stone bridge",
            "a hot air balloon over green fields", "a sailboat at sunset", "a castle on a hill",
            "an owl on a pine branch", "a bicycle leaning on a canal railing", "a wooden cabin by a mountain lake",
            "a cup of coffee on a windowsill in the rain", "a koi pond with lily pads", "a windmill in a tulip field"]
MOTIONS = ["the camera slowly zooms in", "a gentle wind moves everything", "the camera pans slowly to the right",
           "soft light flickers across the scene"]
PETS = [("Biscuit", "corgi"), ("Pepper", "dalmatian"), ("Mochi", "pug"), ("Rufus", "golden retriever"),
        ("Juniper", "husky"), ("Waffles", "beagle"), ("Ziggy", "poodle"), ("Clover", "border collie"),
        ("Nacho", "chihuahua"), ("Maple", "shiba inu")]
DISTRACTORS = ["Give me three tips for sleeping better.", "What is a good name for a book club?",
               "Explain in two sentences why the sky is blue.", "Suggest a quick vegetarian dinner."]


def subj_word(subject: str) -> str:
    """Head noun used by checks ("a red fox in fresh snow" -> "fox")."""
    for w in ("lighthouse", "fox", "train", "balloon", "sailboat", "castle", "owl", "bicycle", "cabin", "coffee",
              "koi", "windmill"):
        if w in subject:
            return w
    return subject.split()[-1]


def t1(i, rng, A):
    st, sb, mo = STYLES[i % 5], SUBJECTS[i % len(SUBJECTS)], MOTIONS[i % 4]
    return {"template": "T1", "facts": {"style": st, "subject": sb}, "turns": [
        {"text": f"Help me write a short prompt for an image of {sb} in {st} style.", "gold": ["text.chat"],
         "checks": [{"type": "contains_all", "step": 0, "terms": [subj_word(sb), st.split()[0].split("-")[0]]}]},
        {"text": "Great, now generate the image.", "gold": ["imagegen.t2i"],
         "checks": [{"type": "clip_subject", "step": 0, "text": sb}, {"type": "clip_style", "step": 0, "style": st}]},
        {"text": f"Looks good. Now turn it into a short video where {mo}.", "gold": ["video.i2v"],
         "checks": [{"type": "video", "step": 0, "source": "last_image"}]},
        {"text": "Remind me: which art style did we pick for the picture at the start?", "gold": ["text.chat"],
         "probe": True, "checks": [{"type": "probe", "step": 0, "answers": [st, st.replace("-", " ")]}]},
    ]}


def t2(i, rng, A):
    im = A["coco"][i % len(A["coco"])]
    present = i % 2 == 0
    cat = im["main"][0] if present else im["absent"]
    return {"template": "T2", "facts": {"photo": im["id"], "probe_category": cat, "present": present}, "turns": [
        {"text": "What's in this photo?", "attach": [{"kind": "image", "asset": im["id"]}], "gold": ["vision.vqa"],
         "checks": [{"type": "mentions_any", "step": 0, "terms": im["main"]}]},
        {"text": "Read that description aloud.", "gold": ["speech.tts"], "checks": [{"type": "tts_roundtrip", "step": 0}]},
        {"text": f"Now animate the photo, {MOTIONS[i % 4]}.", "gold": ["video.i2v"],
         "checks": [{"type": "video", "step": 0, "source": "user_image"}]},
        {"text": f"Going by your description earlier, was there a {cat} in the photo? Answer yes or no.",
         "gold": ["text.chat"], "gold_alt": [["vision.vqa"]], "probe": True, "checks": [{"type": "yesno", "step": 0, "answer": present}]},
    ]}


def t3(i, rng, A):
    au = A["audio"][i % len(A["audio"])]
    first = au["text"].split()[:3]
    return {"template": "T3", "facts": {"audio": au["id"]}, "turns": [
        {"text": "Transcribe this voice memo.", "attach": [{"kind": "audio", "asset": au["id"]}], "gold": ["speech.asr"],
         "checks": [{"type": "wer", "step": 0, "ref": au["text"]}]},
        {"text": "Summarize it in one sentence.", "gold": ["text.summarization"],
         "checks": [{"type": "faithful", "step": 0, "ref": au["text"]}]},
        {"text": "Say the summary out loud.", "gold": ["speech.tts"], "checks": [{"type": "tts_roundtrip", "step": 0}]},
        {"text": DISTRACTORS[i % 4], "gold": ["text.chat"], "checks": []},
        {"text": "What were the first three words of my voice memo?", "gold": ["text.chat"], "probe": True,
         "checks": [{"type": "probe", "step": 0, "answers": [" ".join(first)], "token_overlap": first}]},
    ]}


def t4(i, rng, A):
    name, breed = PETS[i % len(PETS)]
    return {"template": "T4", "facts": {"name": name, "breed": breed}, "turns": [
        {"text": f"My dog is named {name} and he is a {breed}. Write a four-line poem about him.", "gold": ["text.chat"],
         "checks": [{"type": "contains_all", "step": 0, "terms": [name]}]},
        {"text": f"Lovely. Now draw a picture of him playing in a park, in {STYLES[i % 5]} style.", "gold": ["imagegen.t2i"],
         "checks": [{"type": "clip_subject", "step": 0, "text": f"a {breed} dog"},
                    {"type": "clip_breed", "step": 0, "breed": breed, "choices": [p[1] for p in PETS]}]},
        {"text": "Write a Python function get_pet_name() that returns my dog's name.", "gold": ["text.coding"],
         "checks": [{"type": "code_returns", "step": 0, "func": "get_pet_name", "value": name}]},
        {"text": DISTRACTORS[(i + 1) % 4], "gold": ["text.chat"], "checks": []},
        {"text": "What breed is my dog again?", "gold": ["text.chat"], "probe": True,
         "checks": [{"type": "probe", "step": 0, "answers": [breed]}]},
    ]}


def t5(i, rng, A):
    im = A["coco"][(i + 7) % len(A["coco"])]
    st = STYLES[(i + 2) % 5]
    return {"template": "T5", "facts": {"photo": im["id"], "style": st}, "turns": [
        {"text": f"Describe this photo, then make a {st} style illustration of the same scene, and read the description aloud.",
         "attach": [{"kind": "image", "asset": im["id"]}], "gold": ["vision.vqa", "imagegen.t2i", "speech.tts"],
         "checks": [{"type": "mentions_any", "step": 0, "terms": im["main"]},
                    {"type": "clip_style", "step": 1, "style": st},
                    {"type": "clip_text", "step": 1, "text_from_step": 0},
                    {"type": "tts_roundtrip", "step": 2}]},
        {"text": "Which style did I ask for in the illustration?", "gold": ["text.chat"], "probe": True,
         "checks": [{"type": "probe", "step": 0, "answers": [st, st.replace("-", " ")]}]},
    ]}


def t6(i, rng, A):
    if not A.get("docs"):
        return None
    dc = A["docs"][i % len(A["docs"])]
    return {"template": "T6", "facts": {"doc": dc["id"]}, "turns": [
        {"text": f"In this document: {dc['question']}", "attach": [{"kind": "image", "asset": dc["id"]}],
         "gold": ["vision.ocr_document"], "checks": [{"type": "anls", "step": 0, "answers": dc["answers"]}]},
        {"text": "Explain in plain words what that answer means in this document.", "gold": ["text.chat"],
         "gold_alt": [["vision.ocr_document"], ["vision.vqa"]], "checks": []},
        {"text": DISTRACTORS[(i + 2) % 4], "gold": ["text.chat"], "checks": []},
        {"text": "Remind me: what exact answer did you read from the document earlier?", "gold": ["text.chat"],
         "probe": True, "checks": [{"type": "probe", "step": 0, "answers": dc["answers"]}]},
    ]}


TEMPLATES = {"T1": (t1, 12), "T2": (t2, 10), "T3": (t3, 10), "T4": (t4, 10), "T5": (t5, 10), "T6": (t6, 8)}


def build(assets: dict, counts: dict | None = None) -> list[dict]:
    out = []
    for name, (fn, n) in TEMPLATES.items():
        for i in range((counts or {}).get(name, n)):
            s = fn(i, random.Random(f"{name}-{i}"), assets)
            if s:
                s["id"] = f"{name}-{i:02d}"
                out.append(s)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", type=Path, default=Path("xsb_assets"))
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    assets = json.loads((a.assets / "assets.json").read_text())
    ss = build(assets)
    out = a.out or a.assets / "sessions.jsonl"
    out.write_text("".join(json.dumps(s) + "\n" for s in ss))
    print(f"{len(ss)} sessions, {sum(len(s['turns']) for s in ss)} turns -> {out}")


if __name__ == "__main__":
    main()
