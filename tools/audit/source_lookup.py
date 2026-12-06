"""One-off lookup for the paper's match-precision audit: print raw source entries as GitHub notices."""
import io, json, sys, zipfile
import pandas as pd

def notice(msg):
    print(f"::notice::{msg}"[:4000])

which = sys.argv[1]
if which == "openvlm":
    j = json.load(open("snap/OpenVLM.json"))
    notice(f"OpenVLM time={j.get('time')}")
    wanted = ["llava-v1.5-7b", "qwen2.5-vl-7b", "janus-pro-7b", "xgen", "idefics3", "molmoe", "internvl2.5-26b", "internvl2_5-26b"]
    for name, res in j["results"].items():
        meta = res.get("META", {})
        key = (name + " " + json.dumps(meta.get("Method"))).lower()
        if any(w in key for w in wanted):
            notice(f"{name} | Method={meta.get('Method')} | OpenSource={meta.get('OpenSource')} | "
                   f"MathVista={res.get('MathVista')} | MMMU_VAL={res.get('MMMU_VAL')} | OCRBench={res.get('OCRBench')}")
elif which == "lcb":
    j = json.load(open("snap/performances_generation.json"))
    perf = pd.DataFrame(j["performances"])
    start = pd.Timestamp("2025-01-01").value // 10**6
    win = perf[perf["date"] >= start]
    n = win["question_id"].nunique()
    notice(f"LCB window problems={n}")
    links = {m["model_repr"]: m.get("link") for m in j.get("models", [])}
    for m, g in win.groupby("model"):
        if any(k in m for k in ["Nemotron", "Qwen3-235B"]):
            notice(f"{m} | link={links.get(m)} | covered={g['question_id'].nunique()} | mean_pass1={g['pass@1'].mean()}")
elif which == "epoch":
    z = zipfile.ZipFile("snap/epoch_benchmark_data.zip")
    names = z.namelist()
    notice("files=" + ",".join(names))
    targets = ["DeepSeek-R1-Distill-Qwen-1.5B", "DeepSeek-R1-Distill-Llama-70B", "glm-5.2", "gpt-oss-20b", "Qwen3-30B-A3B"]
    for f in names:
        fl = f.lower()
        if not f.endswith(".csv") or not ("gpqa" in fl or "swe" in fl):
            continue
        df = pd.read_csv(io.BytesIO(z.read(f)))
        txt = df.astype(str)
        for t in targets:
            hit = df[txt.apply(lambda c: c.str.contains(t, case=False, regex=False)).any(axis=1)]
            for _, r in hit.iterrows():
                notice(f"{f} | " + " | ".join(f"{k}={v}" for k, v in r.items()))
