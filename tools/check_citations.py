"""Check every reference the paper cites against arXiv, Crossref and the live web.

For each cited refs.bib entry:
  * arXiv id  -> arXiv API record: title similarity and first-author surname;
  * DOI       -> Crossref record: title similarity, first-author surname, year;
  * neither   -> Crossref bibliographic search on title + first author (best hit);
  * url       -> HTTP status of the page.
Writes docs/reports/citation_check.json and .md. Run in CI (the sandbox cannot reach these hosts).
"""
import difflib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = os.environ.get("CITE_PAPER", "paper")          # e.g. paper-acl
SUFFIX = "" if PAPER == "paper" else "_" + PAPER.replace("-", "_").removeprefix("paper_")
UA = {"User-Agent": "atlas-citation-check/1.0 (open-weight model atlas; contact via GitHub issues)"}


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode("utf-8", "replace")


def norm(s):
    s = re.sub(r"\\[a-zA-Z]+|[{}$\\]", "", s or "").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def sim(a, b):
    return round(difflib.SequenceMatcher(None, norm(a), norm(b)).ratio(), 3)


def surname(authors):
    first = re.split(r"\s+and\s+", authors or "")[0].strip()
    if "," in first:
        return norm(first.split(",")[0]).split(" ")[-1] if norm(first.split(",")[0]) else ""
    toks = norm(first).split()
    return toks[-1] if toks else ""


def parse_bib(text):
    out = {}
    for b in re.split(r"\n(?=@)", text):
        m = re.match(r"\s*@(\w+)\{([^,]+),", b)
        if not m:
            continue
        e = {"type": m.group(1).lower(), "id": m.group(2).strip()}
        for f in ["title", "author", "year", "doi", "url", "howpublished", "eprint", "journal", "booktitle", "note"]:
            fm = re.search(r"\b" + f + r"\s*=\s*\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}", b, re.I)
            e[f] = re.sub(r"\s+", " ", fm.group(1)).strip() if fm else ""
        ax = re.search(r"(?:arxiv[^0-9]{0,20}|abs/|eprint\s*=\s*\{)(\d{4}\.\d{4,5})", b, re.I)
        e["arxiv"] = ax.group(1) if ax else ""
        url = e["url"] or e["howpublished"] or e["note"]
        um = re.search(r"https?://[^\s}]+", url)
        e["link"] = um.group(0) if um else ""
        out[e["id"]] = e
    return out


def cited_keys():
    keys = set()
    for p in list((ROOT / PAPER / "sections").glob("*.tex")) + [ROOT / PAPER / "main.tex"]:
        for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", p.read_text()):
            keys.update(k.strip() for k in m.group(1).split(","))
    gen = ROOT / PAPER / "generated"
    if gen.exists():
        for p in gen.glob("*.tex"):
            for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", p.read_text()):
                keys.update(k.strip() for k in m.group(1).split(","))
    # figures.py / analyses write tables with \cite too
    for p in (ROOT / PAPER).glob("*.py"):
        for m in re.finditer(r"\\\\?cite[a-zA-Z]*\{([a-zA-Z0-9_:\-]+(?:,[a-zA-Z0-9_:\-]+)*)\}", p.read_text()):
            keys.update(k.strip() for k in m.group(1).split(","))
    return keys


def arxiv_batch(ids):
    res = {}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        url = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(chunk)
        _, xml = get(url, timeout=60)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        root = ET.fromstring(xml)
        for ent in root.findall("a:entry", ns):
            aid = ent.findtext("a:id", "", ns)
            m = re.search(r"abs/(\d{4}\.\d{4,5})", aid)
            if not m:
                continue
            res[m.group(1)] = {
                "title": re.sub(r"\s+", " ", ent.findtext("a:title", "", ns)).strip(),
                "authors": [a.findtext("a:name", "", ns) for a in ent.findall("a:author", ns)],
                "published": ent.findtext("a:published", "", ns)[:10],
                "summary": re.sub(r"\s+", " ", ent.findtext("a:summary", "", ns)).strip(),
                "comment": re.sub(r"\s+", " ", ent.findtext("{http://arxiv.org/schemas/atom}comment", "", ns) or "").strip(),
                "journal_ref": (ent.findtext("{http://arxiv.org/schemas/atom}journal_ref", "", ns) or "").strip(),
            }
        time.sleep(3)
    return res


def crossref_doi(doi):
    try:
        _, t = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        m = json.loads(t)["message"]
        return {"title": (m.get("title") or [""])[0], "authors": [a.get("family", "") for a in m.get("author", [])],
                "year": (m.get("issued", {}).get("date-parts") or [[None]])[0][0],
                "venue": (m.get("container-title") or [""])[0]}
    except Exception as ex:  # noqa: BLE001
        return {"error": str(ex)[:200]}


def crossref_search(title, author):
    q = urllib.parse.urlencode({"query.bibliographic": title, "query.author": author, "rows": 3})
    try:
        _, t = get("https://api.crossref.org/works?" + q)
        items = json.loads(t)["message"]["items"]
        best = max(items, key=lambda m: sim(title, (m.get("title") or [""])[0])) if items else None
        if not best:
            return {}
        return {"title": (best.get("title") or [""])[0], "authors": [a.get("family", "") for a in best.get("author", [])],
                "year": (best.get("issued", {}).get("date-parts") or [[None]])[0][0], "doi": best.get("DOI"),
                "venue": (best.get("container-title") or [""])[0]}
    except Exception as ex:  # noqa: BLE001
        return {"error": str(ex)[:200]}


def url_status(u):
    try:
        req = urllib.request.Request(u, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read(200000).decode("utf-8", "replace")
            tm = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
            text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", body, flags=re.S | re.I)
            text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text)).strip()
            return {"status": r.status, "final": r.url, "page_title": re.sub(r"\s+", " ", tm.group(1)).strip()[:150] if tm else "",
                    "text": text[:6000]}
    except urllib.error.HTTPError as ex:
        return {"status": ex.code}
    except Exception as ex:  # noqa: BLE001
        return {"status": None, "error": str(ex)[:200]}


def main():
    bib = parse_bib((ROOT / PAPER / "refs.bib").read_text())
    keys = sorted(k for k in cited_keys() if k in bib)
    missing = sorted(k for k in cited_keys() if k not in bib)
    ax = arxiv_batch(sorted({bib[k]["arxiv"] for k in keys if bib[k]["arxiv"]}))
    rows = []
    for k in keys:
        e = bib[k]
        r = {"key": k, "bib_title": e["title"], "bib_author": e["author"][:200], "bib_year": e["year"],
             "bib_venue": e["journal"] or e["booktitle"], "arxiv": e["arxiv"], "doi": e["doi"], "link": e["link"]}
        sn = surname(e["author"])
        if e["arxiv"]:
            a = ax.get(e["arxiv"])
            r["arxiv_record"] = a
            if a:
                r["arxiv_title_sim"] = sim(e["title"], a["title"])
                r["arxiv_first_author_ok"] = bool(sn) and sn in norm(a["authors"][0] if a["authors"] else "")
        if e["doi"]:
            c = crossref_doi(e["doi"])
            r["doi_record"] = c
            if "title" in c:
                r["doi_title_sim"] = sim(e["title"], c["title"])
                r["doi_first_author_ok"] = bool(sn) and bool(c["authors"]) and sn in norm(c["authors"][0])
            time.sleep(0.5)
        if not e["arxiv"] and not e["doi"] and e["type"] not in ("misc", "online") and e["title"]:
            s = crossref_search(e["title"], sn)
            r["search_record"] = s
            if "title" in s:
                r["search_title_sim"] = sim(e["title"], s["title"])
            time.sleep(0.5)
        if e["link"]:
            r["url"] = url_status(e["link"])
        flags = []
        if e["arxiv"] and not r.get("arxiv_record"):
            flags.append("arxiv id not found")
        if r.get("arxiv_title_sim", 1) < 0.85:
            flags.append("arxiv title mismatch")
        if e["arxiv"] and r.get("arxiv_record") and not r.get("arxiv_first_author_ok"):
            flags.append("arxiv first author mismatch")
        if "doi_record" in r and "error" in r["doi_record"]:
            flags.append("doi not resolvable")
        if r.get("doi_title_sim", 1) < 0.85:
            flags.append("doi title mismatch")
        if "doi_record" in r and "title" in r["doi_record"] and not r.get("doi_first_author_ok"):
            flags.append("doi first author mismatch")
        if "search_record" in r and r.get("search_title_sim", 0) < 0.85:
            flags.append("no close crossref match")
        if e["link"] and (r["url"].get("status") or 0) >= 400 or (e["link"] and r["url"].get("status") is None):
            flags.append(f"url status {r['url'].get('status')}")
        r["flags"] = flags
        rows.append(r)
    out = ROOT / "docs/reports"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"citation_check{SUFFIX}.json").write_text(json.dumps({"missing_in_bib": missing, "rows": rows}, indent=1, ensure_ascii=False))
    lines = [f"# Citation check ({len(rows)} cited entries; missing in bib: {missing or 'none'})", ""]
    for r in rows:
        if r["flags"]:
            lines.append(f"- **{r['key']}**: {', '.join(r['flags'])}")
    focus = [k.strip() for k in os.environ.get("CITE_FOCUS", "").split(",") if k.strip()]
    if focus:
        lines += ["", "## Focus keys (full record)", ""]
        byk = {r["key"]: r for r in rows}
        for k in focus:
            r = byk.get(k)
            if not r:
                lines.append(f"- {k}: NOT CITED or NOT IN BIB")
                continue
            got = (r.get("arxiv_record") or r.get("doi_record") or r.get("search_record") or {})
            lines.append(f"- {k}: flags={r['flags'] or 'none'}; arxiv={r['arxiv'] or '-'} sim={r.get('arxiv_title_sim')} "
                         f"first_author_ok={r.get('arxiv_first_author_ok')}; doi={r['doi'] or '-'} sim={r.get('doi_title_sim')}; "
                         f"url={r.get('url')}; record_title={got.get('title')!r}; record_first_author="
                         f"{(got.get('authors') or ['-'])[0]!r}; bib_title={r['bib_title']!r}")
    (out / f"citation_check{SUFFIX}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
