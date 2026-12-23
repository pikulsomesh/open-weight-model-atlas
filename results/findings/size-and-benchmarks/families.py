"""Families from model names (rule written before any score was read). series = one developer line of one generation;
line = everything one developer line released (used for resampling, the more cautious choice)."""
import re
SIZE = r"(?<![A-Za-z0-9.])(\d+x)?\d+([._]\d+)?\s*[bBmM](?![A-Za-z])"
DROP = (r"\b(chat|instruct|it|base|hf|preview|mpo|cot|dpo|sft|rm|si|thinking|qlora|synthetic|interleave|moe|a\d+(\.\d+)?[bm]|depth|"
        r"tiny|small|mini|medium|large|xl|xxl|16k|32k|64k|128k|200k|4k|8k|1m|1048k|hf|2506|dynamic|iss|captioner)\b")
def series(name):
    n = name.split("/")[-1].lower().replace("_", "-")
    n = re.sub(SIZE, " ", n, flags=re.I); n = re.sub(DROP, " ", n); n = re.sub(DROP, " ", n)
    n = re.sub(r"[()\s-]+", "-", n).strip("-")
    return (name.split("/")[0].lower() + "/" if "/" in name else "") + (n or "x")
def line(name):
    if "/" in name:
        o = name.split("/")[0].lower(); return {"openai-community": "openai", "gpt2": "openai", "mistral-community": "mistralai"}.get(o, o)
    if name == "gpt2": return "openai"
    w = re.split(r"[^a-z]+", name.lower().replace("mini-internvl", "internvl").replace("llama-3-vila", "vila").replace("llama-3-", "").strip())[0]
    return {"sharecaptioner": "sharegpt", "mmalaya": "mmalaya", "monkey": "monkey", "cogvlm": "cogvlm", "glm": "cogvlm", "visualglm": "cogvlm", "smolvlm": "idefics", "aki": "aki", "qtunevl": "qtune", "long": "vita", "molmoe": "molmo", "internlm": "internvl", "yi": "yi", "xgen": "xgen", "janus": "deepseek", "omnilmm": "minicpm", "minimonkey": "monkey"}.get(w, w)
if __name__ == "__main__":
    import csv, sys, collections
    for f in sys.argv[1:]:
        g, L = collections.defaultdict(list), collections.Counter()
        for r in csv.DictReader(open(f)): g[series(r["model"])].append((r["model"].split("/")[-1], r["size"])); L[line(r["model"])] += 1
        print("##", f, len(g), "series,", len(L), "lines", L.most_common(12))
        for k, v in g.items():
            s = [float(x[1]) for x in v if x[1]]
            if s and min(s) <= 10 < max(s): print("  spans 10B:", k, [x[0] for x in v])
