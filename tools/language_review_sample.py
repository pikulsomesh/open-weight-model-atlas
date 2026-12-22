"""Throwaway: what the language reader saw in a sample of cards (removed before merge)."""
import json, random, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_claims as lc
from pipeline.common import Http
http = Http(offline=True)
store = json.loads(lc.STORE.read_text())
models = lc.models_of(json.loads((lc.ROOT / "site/data/atlas.json").read_text()))
unmapped, bodies = Counter(), {}
for mid in models:
    b = http.get(f"https://huggingface.co/{mid}/raw/main/README.md")
    if not b:
        continue
    meta, body = lc.split_card(b.decode("utf-8", "replace")); bodies[mid] = body
    raw = meta.get("language"); raw = raw if isinstance(raw, list) else [raw] if raw else []
    unmapped.update(str(x) for x in raw if not lc.code_of(str(x)))
random.seed(0)
no = sorted(m for m in bodies if not store.get(m, {}).get("listed")); yes = sorted(set(bodies) - set(no))
out = {}
for mid in random.sample(no, min(450, len(no))) + random.sample(yes, min(120, len(yes))):
    lines = [" ".join(l.split())[:240] for l in bodies[mid].splitlines()]
    out[mid] = {"claims": {k: v for k, v in store.get(mid, {}).items() if k != "quotes"}, "subs": sorted(models[mid]["subs"]),
                "lines": [l for l in lines if lc.name_re().search(l) or "anguage" in l][:22]}
Path("data/languages/_review.json").write_text(json.dumps({"unmapped": unmapped.most_common(150), "sample": out}, ensure_ascii=False, indent=0))
