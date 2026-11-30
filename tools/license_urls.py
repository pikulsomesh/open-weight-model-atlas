"""Fetch canonical license pages listed in tools/license_urls.yaml into data/license_texts/.

HTML is reduced to plain text (scripts/styles dropped, block tags become newlines) so the
audit can quote clauses verbatim. Run in GitHub Actions; not legal advice.
"""
from __future__ import annotations

import html
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "license_texts"
BLOCK = {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section", "article", "ol", "ul", "table"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg", "nav", "footer", "header"):
            self.skip += 1
        if tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg", "nav", "footer", "header") and self.skip:
            self.skip -= 1
        if tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(body: str) -> str:
    if "<html" not in body[:2000].lower() and "<body" not in body[:5000].lower():
        return body
    p = Text()
    p.feed(body)
    t = html.unescape("".join(p.out))
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", t).strip() + "\n"


def main() -> int:
    urls = yaml.safe_load((ROOT / "tools" / "license_urls.yaml").read_text())["urls"]
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (open-weight-model-atlas license audit)"
    tok = os.environ.get("HF_TOKEN")
    ok = 0
    for name, url in urls.items():
        h = {"Authorization": f"Bearer {tok}"} if tok and "huggingface.co" in url else {}
        try:
            r = s.get(url, headers=h, timeout=60)
        except requests.RequestException as e:
            print(f"{name}: error {e!r}")
            continue
        print(f"{name}: {r.status_code} {len(r.content)} bytes")
        if r.status_code != 200:
            continue
        if r.content[:5] == b"%PDF-":
            try:
                import io
                from pypdf import PdfReader
                text = "\n".join(pg.extract_text() or "" for pg in PdfReader(io.BytesIO(r.content)).pages)
            except Exception as e:  # noqa: BLE001
                print(f"{name}: pdf extract failed {e!r}")
                continue
        else:
            text = to_text(r.text)
        (OUT / f"web_{name}.txt").write_text(f"Source: {url}\n\n{text}")
        ok += 1
    print(f"saved {ok}/{len(urls)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
