"""Score XSB traces: task checks, probes (context retention), routing, latency, memory.

    python -m bench.hotswap.score --runs results/* --assets xsb_assets --out scored

Runs in its own job, after the sessions, so the judges (CLIP ViT-L/14 and whisper-large-v3-turbo,
the same judges as the atlas quality harness) never share memory with the engine being measured.
Writes <out>/scores.jsonl (one line per turn) and prints a short summary.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

STYLE_TEXT = {"watercolor": "a watercolor painting", "pixel-art": "pixel art", "pencil sketch": "a pencil sketch",
              "oil painting": "an oil painting", "3D render": "a 3D render"}
CLIP = "openai/clip-vit-large-patch14"
ASR_JUDGE = "openai/whisper-large-v3-turbo"
STOP = set("a an the of and or to in on at for with is are was were be been it this that i you he she they we my your "
           "his her their our as by from up so but not no".split())


def words(t: str) -> list[str]:
    return re.sub(r"[^a-z0-9' ]+", " ", (t or "").lower()).split()


def wer(ref: str, hyp: str) -> float:
    r, h = words(ref), words(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(len(r), 1)


def anls(pred: str, answers: list[str], tau: float = 0.5) -> float:
    def lev(a, b):
        d = list(range(len(b) + 1))
        for i in range(1, len(a) + 1):
            prev, d[0] = d[0], i
            for j in range(1, len(b) + 1):
                cur = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1]))
                prev, d[j] = d[j], cur
        return d[len(b)]
    p = (pred or "").strip().lower()
    best = 0.0
    for a in answers:
        a = a.strip().lower()
        nl = lev(p, a) / max(len(p), len(a), 1)
        best = max(best, 1 - nl if nl < tau else 0.0)
    return best


def has_term(text: str, term: str) -> bool:
    t = " " + " ".join(words(text)) + " "
    alts = {term.lower(), term.lower().replace("-", " "), term.lower().replace(" ", "-"), term.lower().rstrip("s")}
    return any(f" {a} " in t or f" {a}s " in t for a in alts if a)


def code_returns(text: str, func: str, value: str) -> bool:
    m = re.findall(r"```(?:python)?\s*(.*?)```", text or "", re.S)
    code = max(m, key=len) if m else text or ""
    prog = code + f"\nprint({func}())\n"
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(prog)
    try:
        out = subprocess.run([sys.executable, "-I", f.name], capture_output=True, text=True, timeout=10)
        return out.stdout.strip().strip("'\"") == value
    except Exception:  # noqa: BLE001
        return False


class Judges:
    def __init__(self):
        self._clip = None
        self._asr = None

    def clip(self):
        if self._clip is None:
            import torch
            from transformers import CLIPModel, CLIPProcessor
            self.torch = torch
            self._clip = (CLIPModel.from_pretrained(CLIP).eval(), CLIPProcessor.from_pretrained(CLIP))
        return self._clip

    def img_feats(self, images):
        m, p = self.clip()
        with self.torch.no_grad():
            f = m.get_image_features(**p(images=images, return_tensors="pt"))
        f = self._proj(f, "image_embeds")
        return f / f.norm(dim=-1, keepdim=True)

    def txt_feats(self, texts):
        m, p = self.clip()
        with self.torch.no_grad():
            f = m.get_text_features(**p(text=texts, return_tensors="pt", padding=True, truncation=True))
        f = self._proj(f, "text_embeds")
        return f / f.norm(dim=-1, keepdim=True)

    def _proj(self, f, key):
        """transformers 5 returns a model output whose pooler_output is already projected."""
        if isinstance(f, self.torch.Tensor):
            return f
        e = getattr(f, key, None)
        return e if e is not None else f.pooler_output

    def clipscore(self, image, text) -> float:
        """CLIPScore (Hessel et al. 2021): 100 * max(cos, 0), the atlas t2i harness convention."""
        return float(100 * max((self.img_feats([image]) @ self.txt_feats([text]).T).item(), 0))

    def zero_shot(self, image, labels: list[str]) -> str:
        sims = (self.img_feats([image]) @ self.txt_feats(labels).T)[0]
        return labels[int(sims.argmax())]

    def asr(self, path: str) -> str:
        if self._asr is None:
            from transformers import pipeline
            self._asr = pipeline("automatic-speech-recognition", model=ASR_JUDGE, device="cpu")
        import numpy as np
        import soundfile as sf
        audio, sr = sf.read(path, dtype="float32", always_2d=True)
        audio = audio.mean(axis=1)
        if sr != 16000:  # linear resample, avoids an ffmpeg dependency
            n = int(round(len(audio) * 16000 / sr))
            audio = np.interp(np.linspace(0, len(audio) - 1, n), np.arange(len(audio)), audio).astype("float32")
        return self._asr({"raw": audio, "sampling_rate": 16000},
                         generate_kwargs={"language": "en", "task": "transcribe"})["text"]


def score_turn(rec: dict, run_dir: Path, assets_dir: Path, by_id: dict, J: Judges, prev_image: dict) -> dict:
    from PIL import Image
    res = rec["result"]
    steps = res["steps"]
    sdir = run_dir / "sessions" / rec["session"]
    out = {"session": rec["session"], "template": rec["template"], "turn": rec["turn"], "probe": rec["probe"]}
    pred = [s["route"] for s in steps]
    golds = [rec["gold"]] + [g for g in rec.get("gold_alt", [])]
    out["route_exact"] = pred in golds
    out["route_step_acc"] = sum(a == b for a, b in zip(pred, rec["gold"])) / max(len(rec["gold"]), 1)
    out["errors"] = [s["error"] for s in steps if s.get("error")]

    def step(i):
        return steps[i] if i < len(steps) else None

    def art_path(st):
        return sdir / st["artifact"]["ref"] if st and st.get("artifact") else None

    checks = {}
    for c in rec["checks"]:
        st = step(c.get("step", 0))
        key = c["type"]
        try:
            text = (st or {}).get("text") or ""
            if key == "contains_all":
                checks[key] = float(all(has_term(text, t) for t in c["terms"]))
            elif key in ("probe",):
                ok = any(has_term(text, a) for a in c["answers"])
                if not ok and c.get("token_overlap"):
                    w = words(text)
                    ok = all(x.lower() in w for x in c["token_overlap"][:2])
                checks["probe"] = float(ok)
            elif key == "yesno":
                t = " ".join(words(text)[:6])
                said = "yes" if re.search(r"\byes\b", t) else "no" if re.search(r"\bno\b", t) else None
                checks["probe"] = float(said == ("yes" if c["answer"] else "no"))
            elif key == "mentions_any":
                checks[key] = float(any(has_term(text, t) for t in c["terms"]))
            elif key == "wer":
                checks["asr_wer"] = wer(c["ref"], text)
            elif key == "faithful":
                w = [x for x in words(text) if x not in STOP]
                ref = set(words(c["ref"]))
                checks["summary_support"] = sum(x in ref for x in w) / max(len(w), 1) if w else 0.0
            elif key == "anls":
                checks["anls"] = anls(text, c["answers"])
            elif key == "code_returns":
                checks["code_ok"] = float(code_returns(text, c["func"], c["value"]))
            elif key in ("clip_subject", "clip_style", "clip_breed", "clip_text"):
                p = art_path(st)
                if not p or not p.exists():
                    checks[key] = None
                    continue
                img = Image.open(p).convert("RGB")
                if key == "clip_subject":
                    checks["clip_subject"] = J.clipscore(img, c["text"])
                elif key == "clip_style":
                    labels = [STYLE_TEXT[s] for s in STYLE_TEXT]
                    checks["style_ok"] = float(J.zero_shot(img, labels) == STYLE_TEXT[c["style"]])
                elif key == "clip_breed":
                    labels = [f"a photo of a {b} dog" for b in c["choices"]]
                    checks["breed_ok"] = float(J.zero_shot(img, labels) == f"a photo of a {c['breed']} dog")
                else:
                    src = steps[c["text_from_step"]].get("text") or ""
                    checks["clip_text"] = J.clipscore(img, " ".join(src.split()[:50])) if src else None
                prev_image[rec["session"]] = p
            elif key == "video":
                import numpy as np
                p = art_path(st)
                if not p or not p.with_suffix(".npy").exists():
                    checks["video_ok"] = 0.0
                    continue
                fr = np.load(p.with_suffix(".npy"))
                if c["source"] == "user_image":
                    src_rel = next((x for x in rec.get("attach_paths", []) if x), None)
                    src = Image.open(src_rel) if src_rel else None
                else:
                    src = Image.open(prev_image[rec["session"]]) if rec["session"] in prev_image else None
                ims = [Image.fromarray(f) for f in fr[:: max(1, len(fr) // 4)]]
                if src is not None:
                    sims = (J.img_feats(ims) @ J.img_feats([src.convert("RGB")]).T).flatten()
                    checks["video_src_sim"] = float(sims.mean())
                checks["video_motion"] = float(np.abs(np.diff(fr.astype("float32"), axis=0)).mean())
                checks["video_ok"] = 1.0
            elif key == "tts_roundtrip":
                p = art_path(st)
                spoken = (st or {}).get("prompt_used") or ""
                if not p or not p.exists() or not spoken:
                    checks["tts_wer"] = None
                    continue
                checks["tts_wer"] = min(wer(spoken, J.asr(str(p))), 1.0)
        except Exception as e:  # noqa: BLE001
            checks[key + "_error"] = f"{type(e).__name__}: {e}"[:200]
    for st in steps:                       # remember generated images for later video checks
        if st.get("artifact") and st["artifact"]["kind"] == "image" and st["artifact"].get("produced_by"):
            prev_image[rec["session"]] = sdir / st["artifact"]["ref"]
    out["checks"] = checks
    out["latency"] = {"total_s": res["total_s"], "plan_ms": res["plan_ms"],
                      "load_s": sum(s["load_s"] for s in steps), "run_s": sum(s["run_s"] for s in steps),
                      "first_output_s": steps[0]["first_output_s"] if steps else None,
                      "hits": [h for s in steps for h in s["hits"]], "evicted": [e for s in steps for e in s["evicted"]]}
    out["peak_rss_gb"] = res.get("peak_rss_gb")
    out["available_min_gb"] = rec.get("available_min_gb")
    out["packet_tokens"] = [s.get("packet_tokens") for s in steps]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", type=Path, required=True)
    ap.add_argument("--assets", type=Path, default=Path("xsb_assets"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--part", default="1/1", help="k/n: score every n-th run dir starting at k (parallel scoring)")
    a = ap.parse_args()
    k, n_parts = map(int, a.part.split("/"))
    a.runs = sorted(a.runs)[k - 1::n_parts]
    a.out.mkdir(parents=True, exist_ok=True)
    assets = json.loads((a.assets / "assets.json").read_text())
    by_id = {it["id"]: it for k in ("coco", "audio", "docs") for it in assets.get(k, [])}
    sess = {}
    sp = a.assets / "sessions.jsonl"
    if sp.exists():
        sess = {s["id"]: s for s in map(json.loads, sp.read_text().splitlines())}
    J = Judges()
    n = 0
    with open(a.out / "scores.jsonl", "w") as f:
        for rd in a.runs:
            tp = rd / "traces.jsonl"
            if not tp.exists():
                print(f"skip {rd}: no traces")
                continue
            meta = json.loads((rd / "meta.json").read_text())
            prev_image: dict = {}
            for line in tp.read_text().splitlines():
                rec = json.loads(line)
                turn = sess.get(rec["session"], {}).get("turns", [{}] * (rec["turn"] + 1))[rec["turn"]]
                rec["attach_paths"] = [str(a.assets / by_id[x["asset"]]["path"]) for x in turn.get("attach", [])
                                       if x["asset"] in by_id]
                sc = score_turn(rec, rd, a.assets, by_id, J, prev_image)
                sc["config"] = meta["config"]
                sc["machine"] = meta["machine"]
                sc["run"] = rd.name
                f.write(json.dumps(sc) + "\n")
                n += 1
    print(f"scored {n} turns -> {a.out / 'scores.jsonl'}")


if __name__ == "__main__":
    main()
