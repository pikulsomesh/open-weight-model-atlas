"""Send real requests to a running kit and check the answers (kit-check.yml, or by hand).

    ./kit/atlas-local up &
    python kit/smoke_test.py --tasks chat,code,maths --out smoke.json

Checks are deliberately simple (a known word or number, a file that opens): this shows that every
model starts and answers, not how good it is.
"""
from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


def picture(path: Path, text: str | None) -> Path:
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (512, 384), "white")
    d = ImageDraw.Draw(im)
    if text:
        d.multiline_text((40, 40), text, fill="black", font=ImageFont.load_default(size=34), spacing=14)
    else:
        d.ellipse((140, 80, 370, 310), fill="red")
    im.save(path)
    return path


def data_url(p: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


class Kit:
    def __init__(self, base: str):
        self.base = base.rstrip("/")

    def wait(self, seconds: int) -> dict:
        t0 = time.time()
        while True:
            try:
                return json.loads(urllib.request.urlopen(self.base + "/atlas/status", timeout=5).read())
            except (urllib.error.URLError, OSError):
                if time.time() - t0 > seconds:
                    raise SystemExit(f"no kit on {self.base} after {seconds} s") from None
                time.sleep(1)

    def ask(self, text: str, sid: str, image: Path | None = None, audio: Path | None = None) -> dict:
        parts = [{"type": "text", "text": text}]
        if image:
            parts.append({"type": "image_url", "image_url": {"url": data_url(image, "image/png")}})
        if audio:
            parts.append({"type": "input_audio", "input_audio": {"format": "wav", "data": base64.b64encode(audio.read_bytes()).decode()}})
        body = {"model": "auto", "messages": [{"role": "user", "content": parts}], "atlas": {"session_id": sid}}
        req = urllib.request.Request(self.base + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
        return json.loads(urllib.request.urlopen(req, timeout=3600).read())

    def artifact(self, sid: str, aid: str) -> bytes:
        return urllib.request.urlopen(f"{self.base}/atlas/artifact/{sid}/{aid}", timeout=60).read()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="http://127.0.0.1:8765")
    ap.add_argument("--tasks", default="chat,summary,code,maths,photo,document")
    ap.add_argument("--audio", type=Path, help="a WAV file that says 'the meeting moved to Thursday' for the recording tasks")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--tmp", type=Path, default=Path("."))
    a = ap.parse_args()
    kit = Kit(a.base)
    print("kit:", json.dumps(kit.wait(900)))
    receipt = "CORNER SHOP\nMilk     1.20\nBread    2.35\nTOTAL    3.55"
    # name: (request, image text or "" for a red circle, uses audio, expected route list, pattern in the text answer, artifact kind)
    T = {
        "chat": ("In one sentence, what is the capital of France known for?", None, False, ["text.chat"], r"Paris|Eiffel", None),
        "summary": ("Summarize this in one sentence:\n\nThe library will close for repairs from 3 to 17 May. Books can be returned to the town hall. "
                    "All loans that end in this period are extended by two weeks, and no fines are charged.", None, False,
                    ["text.summarization"], r"clos|repair", None),
        "code": ("Write a Python function that returns the square of a number.", None, False, ["text.coding"], r"def \w+", None),
        "maths": ("A train leaves at 9:40 and arrives at 13:05. How many minutes does the trip take?", None, False, ["text.reasoning"], r"\d", None),
        "photo": ("What shape and colour is in this picture?", "", False, ["vision.vqa"], r"red", None),
        "document": ("What is the total on this receipt?", receipt, False, ["vision.ocr_document"], r"3[.,]55", None),
        "transcribe": ("Transcribe this recording.", None, True, ["speech.asr"], r"thursday", None),
        "recording": ("Which day did the meeting move to?", None, True, ["speech.asr", "text.chat"], r"thursday", None),
        "speak": ("Read this aloud: \"The meeting moved to Thursday at four.\"", None, False, ["speech.tts"], None, "audio"),
        "image": ("Draw a red fox in the snow, watercolour style.", None, False, ["imagegen.t2i"], None, "image"),
        "chain": ("Describe this picture, then read the description aloud.", "", False, ["vision.vqa", "speech.tts"], r"red|circle", "audio"),
    }
    rows = []
    for name in a.tasks.split(","):
        text, img, uses_audio, routes, pat, art = T[name]
        im = picture(a.tmp / f"in_{name}.png", img or None) if img is not None else None
        if uses_audio and not a.audio:
            continue
        t0 = time.time()
        r = kit.ask(text, f"smoke-{name}", im, a.audio if uses_audio else None)
        at, answer = r["atlas"], r["choices"][0]["message"]["content"]
        steps = at["steps"]
        errors = [s["error"] for s in steps if s["error"]]
        size = len(kit.artifact(at["session_id"], at["artifacts"][-1]["id"])) if art and at["artifacts"] else 0
        ok = not errors and [s["route"] for s in steps] == routes and (not pat or bool(re.search(pat, answer, re.I))) and (not art or size > 2000)
        row = {"task": name, "ok": ok, "routes": [s["route"] for s in steps], "models": [s["model"] for s in steps],
               "load_s": [round(s["load_s"], 1) for s in steps], "run_s": [round(s["run_s"], 1) for s in steps],
               "wall_s": round(time.time() - t0, 1), "peak_rss_gb": at.get("peak_rss_gb"), "errors": errors,
               "answer": answer[:400], "artifact_bytes": size}
        if name == "maths":      # small models can get this wrong: reported, but not a failure of the kit
            row["right_answer"] = bool(re.search(r"\b205\b", answer))
            row["note"] = steps[-1].get("note") if steps else None
        rows.append(row)
        print("PASS" if ok else "FAIL", json.dumps(row, ensure_ascii=False), flush=True)
    if a.out:
        a.out.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    print(f"{sum(r['ok'] for r in rows)} of {len(rows)} tasks passed")
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
