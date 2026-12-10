"""Measure each kit model's swap cost on this machine: cold load (page cache dropped), warm load
(files cached), one representative request, and peak resident set of the worker process tree.

    python -m bench.hotswap.profile --assets xsb_assets --repeats 3 --out profile.json

Output feeds router/hotswap/measured_profile.json (kit.py reads it) and the simulator.
"""
from __future__ import annotations

import argparse
import json
import statistics as stx
import threading
import time
from pathlib import Path

from bench.hotswap.run import cpu_info, drop_caches
from router.hotswap.kit import load_kit
from router.hotswap.workers import make_launcher

PROMPT = "a red bicycle leaning against a stone wall, morning light"


def request(spec, tmp: Path, assets: dict, adir: Path, prev: dict) -> dict:
    k = spec.kind
    if k == "tts_kokoro":
        return {"text": "The quick brown fox jumps over the lazy dog near the quiet river bank.", "out": str(tmp / "t.wav")}
    if k == "t2i_diffusers":
        return {"prompt": PROMPT, "out": str(tmp / "t.png")}
    if k == "video_encode":
        return {"prompt": PROMPT, "out": str(tmp / "emb.pt")}
    if k == "video_generate":
        return {"embeds": prev.get("emb", str(tmp / "emb.pt")), "image": prev.get("img"), "out": str(tmp / "v.gif")}
    msg = {"messages": [{"role": "user", "content": "Write three sentences about lighthouses."}], "max_tokens": 128}
    if "speech.asr" in spec.routes and assets.get("audio"):
        msg = {"messages": [{"role": "user", "content": "Transcribe this audio."}],
               "audio": str(adir / assets["audio"][0]["path"]), "max_tokens": 200}
    elif any(r.startswith("vision.") for r in spec.routes) and assets.get("coco"):
        msg = {"messages": [{"role": "user", "content": "Describe this photo."}],
               "image": str(adir / assets["coco"][0]["path"]), "max_tokens": 128}
    return msg


def peak_during(worker, fn):
    peak = [0.0]
    stop = threading.Event()

    def loop():
        while not stop.is_set():
            peak[0] = max(peak[0], worker.rss_gb() or 0.0)
            time.sleep(0.1)
    th = threading.Thread(target=loop, daemon=True)
    th.start()
    try:
        out = fn()
    finally:
        stop.set()
        th.join()
    return out, peak[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--assets", type=Path, default=Path("xsb_assets"))
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    kit = load_kit()
    assets = json.loads((a.assets / "assets.json").read_text()) if (a.assets / "assets.json").exists() else {}
    launch = make_launcher("real")
    tmp = Path("/tmp/hotswap_profile")
    tmp.mkdir(exist_ok=True)
    prev = {"img": None}
    res = {"machine": cpu_info(), "models": {}}
    order = ["sd_turbo"] + [k for k in kit.models if k != "sd_turbo"]      # an image first, for i2v
    for key in order:
        if a.only and key not in a.only:
            continue
        spec = kit.models[key]
        rows = []
        for rep in range(a.repeats):
            for state in ("cold", "warm"):
                if state == "cold" and not drop_caches():
                    print("could not drop caches; cold == warm", flush=True)
                w = launch(spec)
                try:
                    load_s, pk_load = peak_during(w, w.start)
                    out, pk_run = peak_during(w, lambda: w.run(request(spec, tmp, assets, a.assets, prev)))
                    rows.append({"rep": rep, "state": state, "load_s": load_s, "run_s": out.get("run_s"),
                                 "ttft_s": out.get("ttft_s"), "peak_rss_gb": max(pk_load, pk_run)})
                    if key == "sd_turbo":
                        prev["img"] = out.get("path")
                    if key == "ltx_te":
                        prev["emb"] = out.get("path")
                    print(f"{key} {state} rep{rep}: load {load_s:.1f} s run {out.get('run_s', 0):.1f} s "
                          f"peak {max(pk_load, pk_run):.2f} GB", flush=True)
                except Exception as e:  # noqa: BLE001
                    rows.append({"rep": rep, "state": state, "error": f"{type(e).__name__}: {str(e)[:300]}"})
                    print(f"{key} {state} rep{rep}: FAILED {e}", flush=True)
                finally:
                    w.stop()
        ok = [r for r in rows if "error" not in r]

        def med(state, f):
            v = [r[f] for r in ok if r["state"] == state and r.get(f) is not None]
            return stx.median(v) if v else None
        lc, lw, rc, rw = med("cold", "load_s"), med("warm", "load_s"), med("cold", "run_s"), med("warm", "run_s")
        # Python workers memory-map weights lazily: part of the disk read lands in the first request.
        # Swap cost = load + the extra time of the first request after a cold load.
        eff_cold = lc + max(0.0, rc - rw) if None not in (lc, rc, rw) else lc
        res["models"][key] = {"rows": rows, "load_cold_s": eff_cold, "load_warm_s": lw, "run_s": rw,
                              "load_cold_raw_s": lc, "run_cold_s": rc,
                              "mem_gb": max((r["peak_rss_gb"] for r in ok), default=None)}
        a.out.write_text(json.dumps(res, indent=1))
    prof = {k: {f: v[f] for f in ("load_cold_s", "load_warm_s", "run_s", "mem_gb") if v[f] is not None}
            for k, v in res["models"].items()}
    a.out.with_name("measured_profile.json").write_text(json.dumps(prof, indent=1))
    print("MEASURED_PROFILE_BEGIN\n" + json.dumps(prof, indent=1) + "\nMEASURED_PROFILE_END")


if __name__ == "__main__":
    main()
