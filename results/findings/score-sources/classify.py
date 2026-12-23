"""Who ran the scores behind each coverage number. Usage: python3 classify.py <atlas checkout>
Types: evaluator (board or paper ran it), mixed (board holds both kinds, or does not say), submitted (whoever
submits runs it), developer (row points to the model's own page, or board owner = model owner).
Each model takes the strongest type it has, in that order. Rules: source_types.csv."""
import collections, csv, json, re, sys
from pathlib import Path
REPO = Path(sys.argv[1]); H = Path(__file__).resolve().parent; P = H.parent / "source-completeness"
ORD = ["evaluator", "mixed", "submitted", "developer"]
A = json.load(open(REPO / "snapshots/2026-12.2/atlas-2026-12.2.json"))
M = {}; have = collections.defaultdict(set); raws = collections.defaultdict(set)
KEY = [("Open LLM", "evaluator"), ("Epoch", "evaluator"), ("LMArena", "evaluator"), ("OpenCompass", "evaluator"), ("OpenVLM", "evaluator"), ("timm", "evaluator"),
       ("MTEB", "submitted"), ("Video-MME", "submitted"), ("BigCodeBench", "mixed"), ("VBench", "mixed"), ("MMAU", "mixed"), ("VoiceBench", "mixed"),
       ("LongBench", "mixed"), ("LiveCode", "mixed"), ("RULER", "evaluator"), ("OmniBench", "mixed")]
def typ(t, s=""):
    if "reported by the model's authors" in s or "score source Self-reported" in s: return "developer"
    if "score source Third-party" in s: return "evaluator"
    return next(v for k, v in KEY if t.startswith(k))
SAME = lambda t, m: (t.startswith("timm") or (t.startswith("Open LLM") and m.startswith(("HuggingFaceTB/", "HuggingFaceH4/", "huggingface/")))
                     or (t.startswith("BigCodeBench") and m.startswith("bigcode/")) or (t.startswith("RULER") and m.startswith("nvidia/")))
for r in A["records"]:
    m = r["model_id"]
    if m not in M or r["quant_method"] == "none": M[m] = r
    T = {s["id"]: s["title"] for s in r["sources"]}; raw = r.get("raw_scores") or {}
    for ns in (r.get("norm_score") or {}).values():
        if ns and ns.get("value") is not None and ns["evidence_level"] in ("MEASURED", "PUBLISHED"):
            for c in ns["components"]:
                v = raw.get(c, {})
                if v.get("evidence_level") == "PUBLISHED": t = T[v["source"]]; have[m].add((typ(t, v.get("settings") or ""), t, SAME(t, m)))
edge = {m for m in M if M[m]["role"] == "edge"}; low = {m.lower(): m for m in M}
published = {m: set(have[m]) for m in have if m in edge and have[m]}
joins = collections.defaultdict(set)
for r in csv.DictReader(open(P / "per_model.csv")):
    if r["status"] == "missed" and r["model"] in edge: joins[r["model"]].add((typ(r["source"]), r["source"], SAME(r["source"], r["model"])))
R = list(csv.DictReader(open(P / "inputs/probe_rows_2026-12-22.tsv"), delimiter="\t"))
partial = {r["model"]: {("submitted", "MTEB results", False)} for r in R if r["source"] == "mteb" and r["model"] in edge}
unread = collections.defaultdict(set); hub = collections.Counter()
org = lambda s: s.split("/")[0].lower()
for r in R:
    if r["source"] == "mteb" or r["model"] not in edge: continue
    m, b = r["model"], r["source"]
    if not b.startswith("hub:"): continue
    u = re.search(r'"url": "([^"]*)', r["detail"]); u = u[1].lower() if u else ""
    own = m.lower() in u or org(b[4:]) == org(m) or f"huggingface.co/{org(m)}/" in u or f"huggingface.co/blog/{org(m)}/" in u
    k = "developer" if own else "mixed"; hub[k] += 1; unread[m].add((k, b, False))
def add(b, ids, k):
    for m in ids:
        if m.lower() in low and low[m.lower()] in edge: unread[low[m.lower()]].add(("developer" if b == "OmniDocBench" and org(m) == "opendatalab" else k, b, False))
import yaml
new = {s["id"]: s for s in yaml.safe_load(open(P / "inputs/sources_scores_branch.yaml"))["sources"]}
links = lambda t: re.findall(r"huggingface\.co/([\w.-]+/[\w.-]+)", t)
add("OmniDocBench", list(new["omnidocbench"]["aliases"].values()) + links(open(P / "inputs/lb_OmniDocBench.txt").read()), "mixed")
RB = list(new["roboflow_coco"]["aliases"].values())
add("Roboflow COCO", [m for m in RB if org(m) != "roboflow"], "evaluator"); add("Roboflow COCO", [m for m in RB if org(m) == "roboflow"], "developer")
add("Gruber 2026 rerankers", [r["hf_id"] for r in new["gruber_rerank_2026"]["rows"]], "evaluator")
add("EvalPlus",
    [k for v in json.load(open(P / "inputs/lb_evalplus.github.io.txt")).values() for k in links(v.get("link") or "")], "evaluator")
N = len(edge); out = []; acc = collections.defaultdict(set)

for lab, d in (("As published", published), ("+ joins missed", joins), ("+ incomplete MTEB", partial), ("+ boards not read", unread)):
    for m, s in d.items(): acc[m] |= s
    b = collections.Counter(min((x[0] for x in s), key=ORD.index) for s in acc.values()); n = len(acc)
    same = sum(any(x[0] == "evaluator" for x in s) and all(x[2] for x in s if x[0] == "evaluator") for s in acc.values())
    out.append(dict(case=lab, models=N, any_listed=n, **{k: b[k] for k in ORD}, evaluator_pct=round(100*b["evaluator"]/N, 1),
        not_developer=n-b["developer"], not_developer_pct=round(100*(n-b["developer"])/N, 1), evaluator_only_same_org=same, evaluator_other_org_pct=round(100*(b["evaluator"]-same)/N, 1)))
with open(H / "coverage_by_type.csv", "w", newline="") as f: w = csv.DictWriter(f, list(out[0])); w.writeheader(); w.writerows(out)
srcs = collections.Counter((t, k) for s in published.values() for k, t in {(x[0], x[1]) for x in s})
with open(H / "published_by_source.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["source", "type", "fitting_models"]); w.writerows([t, k, n] for (t, k), n in srcs.most_common())
with open(H / "per_model_type.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow("model area as_published after_everything sources".split())
    for m in sorted(edge):
        g = lambda s: min((x[0] for x in s), key=ORD.index) if s else ""
        w.writerow([m, M[m]["area"], g(published.get(m)), g(acc.get(m)), "; ".join(sorted({x[1] for x in acc.get(m, ())}))])
for r in out: print(r)
print(srcs); print("Hub rows", hub, len(unread))
