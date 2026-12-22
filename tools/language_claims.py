"""Which human languages each model supports, read from its model card.

    python tools/language_claims.py                    # read the cards of models not read yet, then build
    python tools/language_claims.py --max-age-days 30  # also re-read cards last read 30 or more days ago
    python tools/language_claims.py --offline          # no network: rebuild the outputs from data/languages

One request per model fetches README.md, which holds both the card's metadata block and its text.
Three kinds of evidence, never mixed:
  listed  the `language:` field of the card metadata (what Hugging Face shows as language tags)
  stated  the card's own text says so ("Supported languages: ...", "fine-tuned for speech recognition in Polish")
  tested  a benchmark result in that language: an atlas score whose test is English
          (tools/language_rules.yaml english_metrics), or a per-language result the publisher reports in the card
`listed` and `stated` are claims by the publisher. Nothing is inferred from a model's name, and a language
that only the base model lists is reported apart (`base`), because a fine-tune may have lost it.

Inputs : site/data/atlas.json, tools/language_rules.yaml
Store  : data/languages/claims.json (what each card said, with the quoted lines, and when it was read)
Outputs: site/data/languages.json (for the site), docs/reports/languages.md (completeness per task)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import pycountry
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

STORE = ROOT / "data" / "languages" / "claims.json"
SITE_OUT = ROOT / "site" / "data" / "languages.json"
REPORT = ROOT / "docs" / "reports" / "languages.md"
MAX_LINES, MAX_CHARS = 12, 400


@lru_cache
def cfg() -> dict:
    return yaml.safe_load((ROOT / "tools" / "language_rules.yaml").read_text())


# ------------------------------------------------------------------ codes and names

@lru_cache(maxsize=None)
def code_of(value: str) -> str | None:
    """Atlas language code for a metadata value ("en", "pt-BR", "zho_Hans", "English"), else None."""
    v = str(value).strip()
    if not v:
        return None
    base = re.split(r"[-_]", v)[0].lower()
    if v.lower().replace("_", "-") in ("zh-yue", "zh-hk"):
        return "yue"
    base = cfg()["code_fixes"].get(base, base)
    lang = None
    if re.fullmatch(r"[a-z]{2}", base):
        lang = pycountry.languages.get(alpha_2=base)
    elif re.fullmatch(r"[a-z]{3}", base) and re.fullmatch(r"[A-Za-z]{3}([-_][A-Za-z]{2,4})?", v):
        lang = pycountry.languages.get(alpha_3=base) or pycountry.languages.get(bibliographic=base)
    if lang:
        c = getattr(lang, "alpha_2", None) or lang.alpha_3
        if getattr(lang, "type", "L") == "S":   # zxx, mul, und: not languages
            return None
        return cfg()["fold"].get(c, cfg()["fold"].get(lang.alpha_3, c))
    return names_to_code().get(v[:1].upper() + v[1:])


def name_of(code: str) -> str:
    if code in cfg()["names"]:
        return cfg()["names"][code]
    lang = pycountry.languages.get(alpha_2=code) if len(code) == 2 else pycountry.languages.get(alpha_3=code)
    return re.sub(r"\s*\(.*\)", "", lang.name).split(";")[0] if lang else code


@lru_cache
def names_to_code() -> dict[str, str]:
    """English names (two-letter ISO languages plus the aliases) -> code, for reading text."""
    out = {}
    for lang in pycountry.languages:
        c = getattr(lang, "alpha_2", None)
        if c:
            c = cfg()["fold"].get(c, c)
            out[re.sub(r"\s*\(.*\)", "", lang.name)] = c
            out[name_of(c)] = c
    out.update(cfg()["aliases"])
    for n in cfg()["not_in_text"]:
        out.pop(n, None)
    return out


@lru_cache
def name_re() -> re.Pattern:
    names = sorted(names_to_code(), key=len, reverse=True)
    latin = [re.escape(n) for n in names if n.isascii() or not re.search(r"[\u3000-\uffff]", n)]
    cjk = [re.escape(n) for n in names if re.search(r"[\u3000-\uffff]", n)]
    return re.compile(rf"(?<![\w-])(?:{'|'.join(latin)})(?!\w)|{'|'.join(cjk)}")


def langs_in(text: str) -> list[str]:
    return list(dict.fromkeys(names_to_code()[m.group(0)] for m in name_re().finditer(text)))


# ------------------------------------------------------------------ reading a card

def split_card(text: str) -> tuple[dict, str]:
    m = re.match(r"\s*---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not m:
        return {}, text
    try:
        meta = yaml.load(m.group(1), Loader=_StrLoader)
    except yaml.YAMLError:
        meta = None
        g = re.search(r"^language:[ \t]*(.*(?:\n[ \t]*-.*)*)", m.group(1), re.M)
        if g:
            meta = {"language": re.findall(r"[A-Za-z][\w-]*", g.group(1))}
    return (meta if isinstance(meta, dict) else {}), text[m.end():]


class _StrLoader(yaml.SafeLoader):
    """SafeLoader that keeps `no` (Norwegian) and friends as text instead of a boolean."""


_StrLoader.yaml_implicit_resolvers = {
    k: [(t, r) for t, r in v if t != "tag:yaml.org,2002:bool"] for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}


def meta_languages(meta: dict) -> tuple[list[str], bool]:
    raw = meta.get("language", meta.get("languages"))
    raw = raw if isinstance(raw, list) else re.split(r"[,\s]+", raw) if isinstance(raw, str) else []
    vals = [str(x) for x in raw if isinstance(x, (str, int))]
    codes = [c for c in (code_of(v) for v in vals) if c]
    multi = any(v.lower() in ("multilingual", "multi-lingual", "mul") for v in vals)
    return list(dict.fromkeys(codes)), multi


CLAIM = re.compile(r"\b(support\w*|languages?|multilingual|bilingual|monolingual|speaks?|"
                   r"(?:pre-?|fine-?)?trained|fine-?tuned|caters|works? (?:best )?(?:in|with)|performs best (?:in|with)|corpus|transcri\w+|speech recognition|text-to-speech|"
                   r"understands?|optimi[sz]ed for|designed for)\b|支持|语言", re.I)
# Lines about something other than what the model can do in a language.
NOT_CLAIM = re.compile(r"\b(benchmark\w*|evaluat\w+|scores?|accuracy|BLEU|leaderboard|not (?:yet )?support\w*|"
                       r"does ?n[o']t|do not|cannot|only supports? .{0,40}(?:currently)|except|coming soon|planned|"
                       r"future|roadmap|unlike|compared|programming|license|licen[cs]ed|tokenizer|citation|arxiv|"
                       r"limitations?|may (?:not|produce)|other than|besides|outperform\w*|WER|CER|exclud\w+|not (?:explicitly |specifically |yet )?trained|"
                       r"instructions? (?:only )?in|TODO|teacher|never|outside|accent|base model additionally|embedding models supporting|originally published|MMLU|CMMLU|government|librar(?:y|ies)|universit\w+|"
                       r"cent(?:er|re) for|researchers|(?:non-)?native \w+ speakers|loss|soon)\b|\w=[\[\"']|即将", re.I)
PERCENT = re.compile(r"\d ?%")
SHARE = re.compile(r"\btrain|\bdata\b|\blanguages\b", re.I)   # "87% code, 13% English": a share of the training data
HEAD = re.compile(r"^\s{0,3}(?:#{1,6}\s+(.*)|\*\*([^*]{3,60})\*\*:?\s*)$")
LANG_HEAD = re.compile(r"\b(?:supported|available|covered|target)?\s*languages?\b(?! models?)|language (?:support|coverage)", re.I)
BAD_HEAD = re.compile(r"programming|coding|evaluat|benchmark|result|performance|limitation|unsupported|language model", re.I)
FIELD = re.compile(r"^\W*(?:supported\s+)?languages?(?:\(s\))?(?:\s*\(NLP\))?(?:\s+support(?:ed)?)?\W*[:|]", re.I)
COUNT = re.compile(r"\b(\d{2,4})\s*\+?\s+(?:(?!programming|coding)[\w-]+\s+){0,2}languages\b", re.I)


def about_other_model(line: str, model: str) -> bool:
    """A list or table line that opens with another model's name ("| Qwen3-ASR-1.7B | Chinese, ..."), or a
    comparison table's language row, where the columns are different models."""
    cells = [c.strip(" *`[]") for c in line.strip("| ").split("|")]
    if line.startswith("|") and len(cells) > 2 and re.match(r"(?:supported )?languages?\b", cells[0], re.I):
        return True
    first = cells[0] if line.startswith("|") else re.sub(r"^[-*+]\s*", "", line)
    if not line.startswith("|") and not re.match(r"[-*+]?\s*\W?[\[`]", line):
        return False
    name = re.split(r"[\]:]| [-–] ", first.strip(" *`["))[0]
    # "Qwen3-ASR-1.7B", "BAAI/llm-embedder"
    if not re.search(r"(?<!\S)(?=\S*[A-Za-z])(?:\S*-\S*\d|\S*\d\S*-|[\w.-]+/[\w.-]+)", name):
        return False

    def squeeze(x):
        return re.sub(r"[^a-z0-9]", "", x.lower())
    own = squeeze(model.split("/")[-1])
    return not own or own not in squeeze(name)


def text_languages(body: str, model: str = "") -> tuple[list[str], list[str], int | None]:
    """(codes, the lines they were read from, "N languages" if the card gives a number)."""
    body = re.sub(r"```.*?(?:```|\Z)", "\n", body, flags=re.S)
    body = re.sub(r"<!--.*?-->|<[^>\n]+>|\]\([^)\n]*\)|!\[", " ", body, flags=re.S)
    codes: dict[str, None] = {}
    quotes: list[str] = []
    count = None
    in_section = 0
    for line in body.splitlines():
        s = " ".join(line.split())
        if not s:
            continue
        h = HEAD.match(line)
        if h:
            title = h.group(1) or h.group(2) or ""
            in_section = 60 if LANG_HEAD.search(title) and not BAD_HEAD.search(title) else 0
            if not in_section:
                continue
        m = COUNT.search(s)
        if m and not NOT_CLAIM.search(s) and not 1900 < int(m.group(1)) < 2100:
            count = max(count or 0, int(m.group(1)))
        found = []
        if about_other_model(s, model):
            continue
        # "**Min Nan (nan)** language": the ISO code in the card beats the name
        if m := re.search(r"\(([a-z]{3})\)\W* language\b", s):
            c = code_of(m.group(1))
            if c:
                codes[c] = None
                quotes.append(s[:MAX_CHARS])
                continue
        # long paragraphs hold unrelated sentences: judge each one alone
        for part in re.split(r"(?<=[.!?。])\s+", s):
            got = langs_in(part)
            if got and PERCENT.search(part) and not SHARE.search(part):
                continue                  # an error rate or another score
            if got and not NOT_CLAIM.search(part) and (in_section or FIELD.match(part) or CLAIM.search(part)):
                found += got
                if len(quotes) < MAX_LINES:
                    quotes.append(part[:MAX_CHARS])
        in_section = max(0, in_section - 1)
        codes.update(dict.fromkeys(found))
    return list(codes), quotes, count


def card_tests(meta: dict) -> list[dict]:
    """Results the publisher reports for a data set in one language (model-index entries)."""
    out, seen = [], set()
    index = meta.get("model-index")
    for entry in index if isinstance(index, list) else []:
        for res in (entry.get("results") or []) if isinstance(entry, dict) else []:
            ds = res.get("dataset") if isinstance(res, dict) else None
            if not isinstance(ds, dict):
                continue
            args = ds.get("args")
            if isinstance(args, dict):
                args = args.get("language") or args.get("lang")
            code = None
            for v in (args, ds.get("config")):
                if isinstance(v, str) and re.fullmatch(r"[a-z]{2,3}(?:[-_][A-Za-z]{2,4})?", v):
                    # "de-en" is a language pair, "zh-CN" a locale; "all" and "raw" are subset names
                    tail = re.split(r"[-_]", v)[1:]
                    if (tail and tail[0].islower() and v.count("-") and code_of(tail[0])) or v in ("all", "raw", "csv", "car", "sts"):
                        continue
                    code = code_of(v)
                if code:
                    break
            if not code:
                continue
            for mt in res.get("metrics") or []:
                if isinstance(mt, dict) and isinstance(mt.get("value"), (int, float)) and code not in seen:
                    seen.add(code)
                    out.append({"lang": code, "dataset": str(ds.get("name") or ds.get("type"))[:80],
                                "metric": str(mt.get("name") or mt.get("type"))[:40], "value": mt["value"]})
    return out


def read_meta(meta: dict) -> dict:
    listed, multi = meta_languages(meta)
    return {k: v for k, v in {"listed": listed, "multilingual": multi, "tests": card_tests(meta)}.items() if v}


def read_card(text: str, model: str = "") -> dict:
    meta, body = split_card(text)
    stated, quotes, count = text_languages(body, model)
    return {**read_meta(meta), **{k: v for k, v in {"stated": stated, "quotes": quotes, "count": count}.items() if v}}


# ------------------------------------------------------------------ store, outputs

def write_whole(path: Path, text: str) -> None:
    """Replace the file in one step, so a stopped run never leaves half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def fetch(ids: list[str], store: dict, today: str, max_minutes: float = 0) -> int:
    """Read the cards of `ids` into the store; returns how many were read. Stops after max_minutes
    (0 = no limit): what is left has no entry, or an old one, and is picked up by the next run."""
    from pipeline._env import get_key
    from pipeline.common import Http, log

    http = Http(token=get_key("HF_TOKEN"), min_interval_s=0.12, max_age_s=0)
    start, n = time.monotonic(), 0
    for i, mid in enumerate(ids):
        if max_minutes and time.monotonic() - start > max_minutes * 60:
            log(f"language_claims: stopped after {max_minutes:g} minutes, {len(ids) - i} cards left for the next run")
            break
        url = f"https://huggingface.co/{mid}/raw/main/README.md"
        body = http.get(url)
        meta = None
        if body is None and http._cache_path(url).exists():
            # cards behind a license click: the Hub still gives out their metadata, not their text
            meta = (http.get_json(f"https://huggingface.co/api/models/{mid}") or {}).get("cardData")
        if body is None and not http._cache_path(url).exists():
            continue                      # the Hub did not answer (as opposed to "no such card"): try next time
        if body is None and not meta and mid in store and not store[mid].get("no_card"):
            continue                      # keep the earlier reading when the card disappears
        n += 1
        try:
            got = (read_card(body.decode("utf-8", "replace"), mid) if body
                   else {**read_meta(meta), "no_text": True} if meta else {"no_card": True})
        except Exception as e:            # one odd card must not stop the run; it counts as unread
            log(f"language_claims: could not read the card of {mid}: {e!r}")
            continue
        store[mid] = {"read": today, **got}
        if i % 500 == 499:
            log(f"language_claims: {i + 1}/{len(ids)} cards")
    return n


def models_of(atlas: dict) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for r in atlas["records"]:
        m = out.setdefault(r["model_id"], {"base": None, "subs": set(), "metrics": set(), "role": r["role"]})
        m["base"] = m["base"] or r.get("base_model")
        m["subs"] |= {r["sub_area"], *(r.get("secondary_sub_areas") or [])}
        m["metrics"] |= set(r.get("raw_scores") or {})
    return out


def build(models: dict[str, dict], store: dict) -> dict:
    """site/data/languages.json: per model l=listed, s=stated only in the text, t=tested, n=count claimed,
    m=1 if tagged multilingual without a full list, b=languages only its base model claims."""
    english = set(cfg()["english_metrics"])
    out, used = {}, set()
    for mid, m in sorted(models.items()):
        c = store.get(mid, {})
        e: dict = {}
        if c.get("listed"):
            e["l"] = c["listed"]
        extra = [x for x in c.get("stated", []) if x not in c.get("listed", [])]
        if extra:
            e["s"] = extra
        tested = {t["lang"]: "card" for t in c.get("tests", [])}
        if m["metrics"] & english:
            tested["en"] = "atlas"
        if tested:
            e["t"] = tested
        if c.get("count"):
            e["n"] = c["count"]
        if c.get("multilingual"):
            e["m"] = 1
        if not e.get("l") and not e.get("s") and m["base"] in store:
            b = store[m["base"]]
            base = list(dict.fromkeys(b.get("listed", []) + b.get("stated", [])))
            if base:
                e["b"] = base
        if e:
            out[mid] = e
            used |= {*e.get("l", []), *e.get("s", []), *tested, *e.get("b", [])}
    return {"names": {c: name_of(c) for c in sorted(used)}, "not_applicable": cfg()["not_applicable"], "models": out}


def report(models: dict[str, dict], data: dict, store: dict, today: str) -> str:
    skip = set(cfg()["not_applicable"])
    per: dict[str, Counter] = defaultdict(Counter)
    langs: Counter = Counter()
    asr_tts: dict[str, Counter] = defaultdict(Counter)
    for mid, m in models.items():
        e = data["models"].get(mid, {})
        keys = ["all models"] if not m["subs"] <= skip else []
        claim = set(e.get("l", [])) | set(e.get("s", []))
        if keys:
            langs.update(claim)
        for k in keys + sorted(m["subs"]):
            p = per[k]
            p["models"] += 1
            p["listed"] += bool(e.get("l"))
            p["stated"] += bool(e.get("s") and not e.get("l"))
            p["base"] += bool(e.get("b"))
            p["vague"] += bool(not claim and not e.get("b") and (e.get("m") or e.get("n")))
            p["non_english"] += bool(claim - {"en"})
            p["tested_en"] += "en" in e.get("t", {})
            p["tested_other"] += bool(set(e.get("t", {})) - {"en"})
            if k in ("speech.asr", "speech.tts", "text.chat"):
                asr_tts[k].update(claim)
    L = [f"# Languages each model supports ({today})", "",
         "Generated by `tools/language_claims.py` from each model's card. Listed and stated languages are claims by "
         "the publisher, not test results. The metadata list is copied as it is. Reading the text can go wrong: in a "
         "hand check of 100 random models with a language taken from the text (2026-12-22), about 90 were right; most errors "
         "added English.", "",
         f"- Cards read: {sum(1 for m in models if m in store and not store[m].get('no_card'))} of {len(models)} models "
         f"({sum(1 for m in models if store.get(m, {}).get('no_text'))} of them metadata only, because their text is behind a license click)",
         f"- Different languages claimed: {len(langs)}", "",
         "| Task | Models | Listed in card metadata | Only in card text | No list, base model has one | Only \"multilingual\" or a number | Nothing | Claims a language other than English | Tested in English | Tested in another language |",
         "|---|---|---|---|---|---|---|---|---|---|"]

    def pct(a, b):
        return f"{a} ({100 * a / b:.0f}%)" if b else "0"
    order = ["all models"] + sorted((k for k in per if k != "all models" and k not in skip), key=lambda k: -per[k]["models"]) \
        + sorted(k for k in per if k in skip)
    for k in order:
        p, n = per[k], per[k]["models"]
        none = n - p["listed"] - p["stated"] - p["base"] - p["vague"]
        label = k + (" (language not applicable, not in the total)" if k in skip else "")
        L.append(f"| {label} | {n} | {pct(p['listed'], n)} | {pct(p['stated'], n)} | {pct(p['base'], n)} | {pct(p['vague'], n)} "
                 f"| {pct(none, n)} | {pct(p['non_english'], n)} | {pct(p['tested_en'], n)} | {pct(p['tested_other'], n)} |")
    L += ["", "Models per claimed language (top 40), all tasks and three common ones:", "",
          "| Language | All | Chat | Speech to text | Text to speech |", "|---|---|---|---|---|"]
    for c, n in sorted(langs.items(), key=lambda kv: (-kv[1], kv[0]))[:40]:
        L.append(f"| {name_of(c)} | {n} | {asr_tts['text.chat'][c]} | {asr_tts['speech.asr'][c]} | {asr_tts['speech.tts'][c]} |")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--atlas", type=Path, default=ROOT / "site" / "data" / "atlas.json")
    ap.add_argument("--max-age-days", type=int, default=None)
    ap.add_argument("--max-minutes", type=float, default=15, help="stop reading cards after this long (0 = no limit)")
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args(argv)
    today = dt.date.today().isoformat()
    models = models_of(json.loads(a.atlas.read_text()))
    store = json.loads(STORE.read_text()) if STORE.exists() else {}
    if not a.offline:
        old = (dt.date.today() - dt.timedelta(days=a.max_age_days)).isoformat() if a.max_age_days is not None else ""
        want = sorted(set(models) | {m["base"] for m in models.values() if m["base"]})
        todo = [m for m in want if m not in store or store[m]["read"] <= old]
        n = fetch(todo, store, today, a.max_minutes)
        print(f"language_claims: read {n} of {len(todo)} cards due, {len(store)} in the store")
        write_whole(STORE, "{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}"
                                                  for k, v in sorted(store.items())) + "\n}\n")
    data = build(models, store)
    page = report(models, data, store, today)
    write_whole(SITE_OUT, json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    write_whole(REPORT, page)
    print(f"language_claims: {len(data['models'])} of {len(models)} models with language information")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
