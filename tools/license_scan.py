"""Read what every cataloged model says about its license and its parents (GitHub Actions; needs the Hub).

    python tools/license_scan.py                 # read models that are not in the store yet, or could not be read
    python tools/license_scan.py --full          # read every model again
    python tools/license_scan.py --limit 50

The Hub's license tag is what the uploader chose; it can be missing, or looser than the license of the
model it was built from. This collects the evidence needed to check that, for every model in
site/data/atlas.json: card license fields, license files in the repo root, the card's license section, the
card lines that name a parent model, and the parent names left in config.json. It decides nothing:
pipeline/license_lineage.py and curated/license_lineage.yaml do.

Output: data/license_scan/scan.jsonl.gz (one row per model, sorted) and data/license_scan/texts.json.gz
(license file texts by SHA-256 prefix). Not legal advice.
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
HF = "https://huggingface.co"
OUT = ROOT / "data" / "license_scan"
SCAN, TEXTS = OUT / "scan.jsonl.gz", OUT / "texts.json.gz"
API_PER_S, FILE_PER_S = 3.0, 10.0       # below the Hub's limits for a free token
LIC_FILE = re.compile(r"^[^/]*(licen[cs]e|use[_-]?policy|usage[_-]?policy|notice|acceptable[_-]use|terms|copying)[^/]*$", re.I)
NOT_TEXT = re.compile(r"\.(py|json|ya?ml|safetensors|bin|png|jpe?g|svg|pdf)$", re.I)
LICENSE_LINE = re.compile(r"licen[cs]e|commercial|research (use )?only|research purposes|terms of use|许可|商用", re.I)
PARENT_LINE = re.compile(
    r"\b(based (up)?on|built (up)?(on|with|from|using)|build upon|fine-?tun\w*|initiali[sz]\w+|derived? from|derivative|"
    r"base[ _-]?model|backbone|language model|\bLLM\b|merge[ds]?|distill\w*|encoder|continu\w+ (pre-?)?train\w*|adapt\w+ from|"
    r"trained from|extends|version of|weights (of|from)|converted from)\b|基于|微调", re.I)
HF_LINK = re.compile(r"huggingface\.co/((?!datasets/|spaces/|papers/|docs/|blog/|collections/)[\w.-]+/[\w.-]+)")


class Pace:
    """Spread requests evenly over time, across threads."""

    def __init__(self, per_s: float) -> None:
        self.gap, self.next, self.lock = 1 / per_s, 0.0, threading.Lock()

    def wait(self) -> None:
        with self.lock:
            now = time.monotonic()
            at = max(now, self.next)
            self.next = at + self.gap
        time.sleep(max(0.0, at - now))


class Hub:
    def __init__(self, token: str | None) -> None:
        self.head = {"User-Agent": "open-weight-model-atlas-license-scan/0.1"}
        if token:
            self.head["Authorization"] = f"Bearer {token}"
        self.api, self.files, self.local = Pace(API_PER_S), Pace(FILE_PER_S), threading.local()

    def get(self, url: str, pace: Pace, params=None) -> requests.Response | None:
        """The response, or None when the Hub kept failing (the row is then not stored, and is read next time)."""
        s = getattr(self.local, "s", None)
        if s is None:
            s = self.local.s = requests.Session()
        for attempt in range(6):
            pace.wait()
            try:
                r = s.get(url, params=params, headers=self.head, timeout=60)
            except requests.RequestException:
                time.sleep(2 ** attempt)
                continue
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(int(r.headers.get("Retry-After") or 0) or 15 * (attempt + 1))
                continue
            return r
        return None


def as_list(x) -> list:
    return [] if x is None else x if isinstance(x, list) else [x]


def split_card(md: str) -> tuple[dict, str]:
    m = re.match(r"\s*---\s*\n(.*?)\n---\s*(?:\n|$)", md, re.S)
    if not m:
        return {}, md
    try:
        meta = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        meta = None
    return meta if isinstance(meta, dict) else {}, md[m.end():]


def license_section(body: str) -> str | None:
    m = re.search(r"^(#{1,5})\s*[^\n]*\b(licen[cs]e|licensing|terms of use|usage terms)\b[^\n]*$", body, re.I | re.M)
    if not m:
        return None
    rest = body[m.end():]
    nxt = re.search(rf"^#{{1,{len(m.group(1))}}}\s", rest, re.M)
    return (rest[: nxt.start()] if nxt else rest).strip()[:2500] or None


def card_lines(body: str, pat: re.Pattern, limit: int) -> list[str]:
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    out = []
    for line in body.splitlines():
        line = " ".join(line.split())
        if line and pat.search(line) and not line.startswith(("@", "![", "<img")):
            # a long paragraph: keep the sentences that matter
            parts = [line] if len(line) <= 400 else [s for s in re.split(r"(?<=[.!?。])\s*", line) if pat.search(s)]
            out += [p[:400] for p in parts]
        if len(out) >= limit:
            break
    return list(dict.fromkeys(out))[:limit]


def config_parents(cfg, path: str = "") -> list[list[str]]:
    """[key path, value] of every string in config.json that names a model the weights came from."""
    out = []
    if isinstance(cfg, dict):
        for k, v in cfg.items():
            p = f"{path}.{k}" if path else str(k)
            if isinstance(v, str) and v and re.search(r"name_or_path|base_model|_model_name|llm_path|vision_tower|_repo(_id)?$", k):
                out.append([p, v[:200]])
            elif isinstance(v, dict):
                out += config_parents(v, p)
    return out[:12]


def read_model(hub: Hub, mid: str, texts: dict) -> dict | None:
    row = {"model_id": mid, "read": dt.date.today().isoformat()}
    r = hub.get(f"{HF}/api/models/{mid}", hub.api, params=[("expand[]", e) for e in ("siblings", "cardData", "gated", "tags")])
    if r is None:
        return None
    if r.status_code != 200:
        return {**row, "status": r.status_code}
    d = r.json()
    cd = d.get("cardData") or {}
    names = [s["rfilename"] for s in d.get("siblings") or []]
    row |= {"status": 200, "id_now": d.get("id"), "license": cd.get("license"), "license_name": cd.get("license_name"),
            "license_link": cd.get("license_link"), "gated": d.get("gated") or False,
            "base_model": [b for b in as_list(cd.get("base_model")) if isinstance(b, str)],
            "base_tags": [t[11:] for t in d.get("tags") or [] if t.startswith("base_model:") and t.count(":") >= 2]}
    get = lambda f: hub.get(f"{HF}/{mid}/resolve/main/{f}", hub.files)
    if "README.md" in names:
        r = get("README.md")
        if r is None:
            return None
        if r.status_code == 200:
            _, body = split_card(r.content.decode("utf-8", "replace"))
            row |= {"section": license_section(body), "license_lines": card_lines(body, LICENSE_LINE, 12),
                    "parent_lines": card_lines(body, PARENT_LINE, 30),
                    "links": list(dict.fromkeys(HF_LINK.findall(body)))[:25]}
    files = {}
    for f in [n for n in names if LIC_FILE.match(n) and not NOT_TEXT.search(n)][:4]:
        r = get(f)
        if r is not None and r.status_code == 200:
            t = r.content.decode("utf-8", "replace")
            h = hashlib.sha256(t.encode()).hexdigest()[:12]
            texts.setdefault(h, t[:60000])
            files[f] = h
        else:
            files[f] = f"http {r.status_code if r is not None else 'none'}"
    row["files"] = files
    if "config.json" in names:
        r = get("config.json")
        try:
            row["config"] = config_parents(r.json()) if r is not None and r.status_code == 200 else None
        except ValueError:
            row["config"] = None
    return row


def load_store() -> tuple[dict, dict]:
    rows = {}
    if SCAN.exists():
        with gzip.open(SCAN, "rt") as f:
            rows = {r["model_id"]: r for r in map(json.loads, f)}
    texts = json.loads(gzip.open(TEXTS, "rt").read()) if TEXTS.exists() else {}
    return rows, texts


def save_store(rows: dict, texts: dict) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    body = "".join(json.dumps({k: v for k, v in rows[m].items() if v not in (None, [], {})}, ensure_ascii=False) + "\n" for m in sorted(rows))
    for path, data in ((SCAN, body), (TEXTS, json.dumps(texts, ensure_ascii=False, sort_keys=True))):
        with open(path, "wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as g:   # same input, same bytes
            g.write(data.encode())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--max-minutes", type=float, default=150)
    a = ap.parse_args()
    atlas = json.loads((ROOT / "site" / "data" / "atlas.json").read_text())
    rows, texts = load_store()
    want = {}
    for r in atlas["records"]:
        want.setdefault(r["model_id"], r["role"] != "edge")
        # parents too, so that a parent outside the catalog can be checked as well
        if r.get("base_model") and "/" in r["base_model"]:
            want.setdefault(r["base_model"], True)
    todo = [m for m, _ in sorted(want.items(), key=lambda kv: (kv[1], kv[0]))
            if a.full or rows.get(m, {}).get("status") != 200]   # a repo that refused last time is asked again
    todo = todo[: a.limit] if a.limit else todo
    hub, end, failed = Hub(os.environ.get("HF_TOKEN") or None), time.monotonic() + 60 * a.max_minutes, []
    print(f"{len(want)} models, {len(todo)} to read", flush=True)

    def one(mid: str) -> None:
        if time.monotonic() > end:
            failed.append(mid)
            return
        try:
            row = read_model(hub, mid, texts)
        except Exception as e:   # one odd repo must not lose the others
            print(f"  {mid}: {e!r}", flush=True)
            row = None
        if row is None:
            failed.append(mid)
        elif row["status"] == 200 or rows.get(mid, {}).get("status") != 200:   # never lose a card already read
            rows[mid] = row

    with ThreadPoolExecutor(12) as ex:
        for i, _ in enumerate(ex.map(one, todo), 1):
            if i % 250 == 0:
                print(f"  {i}/{len(todo)}, {len(failed)} not read", flush=True)
    save_store(rows, texts)
    print(f"stored {len(rows)} models, {len(texts)} license texts; not read: {len(failed)} {failed[:10]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
