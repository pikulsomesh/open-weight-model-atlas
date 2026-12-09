"""Phase 2 literature sweep: OpenAlex (+ arXiv gap-fill, optional Semantic Scholar).

Reads config/lit_queries.yaml and config/seed_papers.yaml and writes, into --out-dir
(default raw/):

  papers.csv            one row per de-duplicated work
  seed_resolution.csv   what each seed resolved to on OpenAlex (catches wrong ids)
  run_meta.json         date, counts, and which key tiers were used (never values)

Steps
  1. OpenAlex /works search per query, publication_year >= from_year, twice:
     top-N by relevance and top-N by cited_by_count.
  2. Seeds: resolve each on OpenAlex, then one hop: works citing it (top-N by
     citations, same year filter) and the works it references.
  3. arXiv API: newest preprints (last `arxiv_months`) per query, because OpenAlex
     lags on brand-new arXiv papers. ~3 s between calls as arXiv asks.
  4. De-duplicate: OpenAlex id, then DOI, then arXiv id, then normalized title+year.
     The kept record is the one with a DOI and the highest citation count; the
     themes/queries/found_via tags of all merged records are unioned.
  5. Optional Semantic Scholar enrichment (TLDR, influential citations) by DOI /
     arXiv id. Uses the shared public pool when S2_API_KEY is unset; failures are
     logged and skipped, never fatal.

Keys come from the environment only (see pipeline/_env.py); every source works
without one. Usage:

  python -m pipeline.ingest_openalex [--out-dir raw] [--no-arxiv] [--no-s2]
                                     [--max-queries N] [--dry-run]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import difflib
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Iterable

import yaml

from pipeline._env import get_key

ROOT = Path(__file__).resolve().parents[1]
OPENALEX = "https://api.openalex.org"
ARXIV = "https://export.arxiv.org/api/query"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch"
UA = "open-model-atlas-lit-sweep/0.1 (+https://github.com/; research crawler)"

OA_SELECT = ",".join([
    "id", "doi", "display_name", "publication_year", "publication_date", "type",
    "cited_by_count", "abstract_inverted_index", "primary_location", "locations",
    "authorships", "topics", "referenced_works",
])

FIELDS = [
    "openalex_id", "doi", "arxiv_id", "title", "year", "pub_date", "venue", "type",
    "cited_by_count", "first_author", "n_authors", "topics", "themes", "queries",
    "found_via", "url", "s2_tldr", "s2_influential_citations", "abstract",
]

ARXIV_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|10\.48550/arxiv\.)(\d{4}\.\d{4,5})", re.I)
STOP = set("a an and the of for in on to with via by from is are at as or vs".split())


# --------------------------------------------------------------------------- utils

def log(msg: str) -> None:
    print(f"[lit] {msg}", file=sys.stderr, flush=True)


def norm_doi(doi: str | None) -> str:
    if not doi:
        return ""
    d = doi.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d


def norm_title(t: str | None) -> str:
    t = (t or "").lower()
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return " ".join(t.split())


def reconstruct_abstract(inv: dict[str, list[int]] | None) -> str:
    """OpenAlex stores abstracts as {word: [positions]}; rebuild the text."""
    if not inv:
        return ""
    pos: dict[int, str] = {}
    for word, idxs in inv.items():
        for i in idxs:
            pos[i] = word
    return " ".join(pos[i] for i in sorted(pos))


def find_arxiv_id(*texts: str | None) -> str:
    for t in texts:
        if t:
            m = ARXIV_RE.search(t)
            if m:
                return m.group(1)
    return ""


def title_similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm_title(a), norm_title(b)).ratio()


class Http:
    """Tiny requests wrapper with polite pacing and retry on 429/5xx."""

    def __init__(self, min_interval: float, dry_run: bool = False):
        import requests  # local import so --help works without deps

        self.s = requests.Session()
        self.s.headers["User-Agent"] = UA
        self.min_interval = min_interval
        self.last = 0.0
        self.calls = 0
        self.errors = 0
        self.dry_run = dry_run

    def _wait(self) -> None:
        gap = time.monotonic() - self.last
        if gap < self.min_interval:
            time.sleep(self.min_interval - gap)
        self.last = time.monotonic()

    def get(self, url: str, params: dict | None = None, *, method: str = "GET",
            json_body: Any = None, headers: dict | None = None, tries: int = 5):
        if self.dry_run:
            log(f"DRY {method} {url} {params}")
            return None
        backoff = 2.0
        for attempt in range(tries):
            self._wait()
            self.calls += 1
            try:
                r = self.s.request(method, url, params=params, json=json_body,
                                   headers=headers, timeout=60)
            except Exception as e:  # network error
                log(f"network error {e!r} on {url}; retry {attempt + 1}/{tries}")
                time.sleep(backoff)
                backoff *= 2
                continue
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                wait = float(r.headers.get("Retry-After") or backoff)
                log(f"HTTP {r.status_code} on {url}; sleeping {wait:.0f}s")
                time.sleep(min(wait, 120))
                backoff *= 2
                continue
            log(f"HTTP {r.status_code} on {url} params={params}: {r.text[:200]}")
            self.errors += 1
            return r
        self.errors += 1
        return None


# --------------------------------------------------------------------------- OpenAlex

class OpenAlex:
    def __init__(self, http: Http, api_key: str | None, mailto: str | None):
        self.http = http
        self.base = {}
        if api_key:
            self.base["api_key"] = api_key
        if mailto:
            self.base["mailto"] = mailto
        self.use_select = True

    def _get(self, path: str, params: dict | None = None) -> dict | None:
        p = dict(self.base)
        p.update(params or {})
        if self.use_select and "select" not in p and not path.startswith("/works/"):
            p["select"] = OA_SELECT
        r = self.http.get(OPENALEX + path, p)
        if r is not None and r.status_code == 400 and "select" in p:
            log("OpenAlex rejected select=; retrying without it for the rest of the run")
            self.use_select = False
            p.pop("select")
            r = self.http.get(OPENALEX + path, p)
        if r is None or r.status_code != 200:
            return None
        return r.json()

    def works(self, filt: str, *, search: str | None = None, sort: str | None = None,
              n: int = 50) -> list[dict]:
        out: list[dict] = []
        page = 1
        while len(out) < n:
            params = {"filter": filt, "per-page": min(200, n), "page": page}
            if search:
                params["search"] = search
            if sort:
                params["sort"] = sort
            data = self._get("/works", params)
            if not data:
                break
            res = data.get("results", [])
            out.extend(res)
            if len(res) < params["per-page"]:
                break
            page += 1
        return out[:n]

    def work(self, ident: str) -> dict | None:
        return self._get(f"/works/{ident}")

    def by_ids(self, ids: list[str]) -> list[dict]:
        out = []
        short = [i.rsplit("/", 1)[-1] for i in ids]
        for k in range(0, len(short), 50):
            chunk = short[k:k + 50]
            data = self._get("/works", {"filter": "openalex_id:" + "|".join(chunk),
                                        "per-page": 50})
            if data:
                out.extend(data.get("results", []))
        return out


def oa_record(w: dict, *, theme: str = "", query: str = "", via: str = "") -> dict:
    loc = w.get("primary_location") or {}
    src = (loc.get("source") or {}) if isinstance(loc, dict) else {}
    urls = [loc.get("landing_page_url") or ""]
    for l2 in w.get("locations") or []:
        urls.append((l2 or {}).get("landing_page_url") or "")
        urls.append((l2 or {}).get("pdf_url") or "")
    doi = norm_doi(w.get("doi"))
    arxiv = find_arxiv_id(doi, *urls)
    auths = w.get("authorships") or []
    first = ""
    if auths:
        first = ((auths[0] or {}).get("author") or {}).get("display_name") or ""
    topics = "; ".join(t.get("display_name", "") for t in (w.get("topics") or [])[:3])
    venue = src.get("display_name") or ""
    if not venue and arxiv:
        venue = "arXiv"
    return {
        "openalex_id": (w.get("id") or "").rsplit("/", 1)[-1],
        "doi": doi,
        "arxiv_id": arxiv,
        "title": w.get("display_name") or w.get("title") or "",
        "year": w.get("publication_year") or "",
        "pub_date": w.get("publication_date") or "",
        "venue": venue,
        "type": w.get("type") or "",
        "cited_by_count": w.get("cited_by_count") or 0,
        "first_author": first,
        "n_authors": len(auths),
        "topics": topics,
        "themes": {theme} if theme else set(),
        "queries": {query} if query else set(),
        "found_via": {via} if via else set(),
        "url": (f"https://doi.org/{doi}" if doi else
                f"https://arxiv.org/abs/{arxiv}" if arxiv else w.get("id") or ""),
        "s2_tldr": "",
        "s2_influential_citations": "",
        "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
        "_refs": w.get("referenced_works") or [],
    }


# --------------------------------------------------------------------------- arXiv

def arxiv_query_string(q: str) -> str:
    toks = [t for t in re.findall(r"[A-Za-z0-9.\-#]+", q) if t.lower() not in STOP]
    toks = [t for t in toks if len(t) > 1]
    return " AND ".join(f"all:{t}" for t in toks)


def parse_arxiv_feed(xml_text: str) -> list[dict]:
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml_text)
    out = []
    for e in root.findall("a:entry", ns):
        idurl = (e.findtext("a:id", default="", namespaces=ns) or "").strip()
        aid = re.sub(r"v\d+$", "", idurl.rsplit("/abs/", 1)[-1])
        if not re.match(r"^\d{4}\.\d{4,5}$", aid):
            continue
        published = (e.findtext("a:published", default="", namespaces=ns) or "")[:10]
        doi = norm_doi(e.findtext("arxiv:doi", default="", namespaces=ns))
        jref = e.findtext("arxiv:journal_ref", default="", namespaces=ns) or ""
        authors = [a.findtext("a:name", default="", namespaces=ns)
                   for a in e.findall("a:author", ns)]
        title = " ".join((e.findtext("a:title", default="", namespaces=ns) or "").split())
        abstract = " ".join((e.findtext("a:summary", default="", namespaces=ns) or "").split())
        out.append({
            "openalex_id": "", "doi": doi, "arxiv_id": aid, "title": title,
            "year": int(published[:4]) if published else "", "pub_date": published,
            "venue": jref.strip() or "arXiv", "type": "preprint", "cited_by_count": 0,
            "first_author": authors[0] if authors else "", "n_authors": len(authors),
            "topics": "", "themes": set(), "queries": set(), "found_via": set(),
            "url": f"https://arxiv.org/abs/{aid}", "s2_tldr": "",
            "s2_influential_citations": "", "abstract": abstract, "_refs": [],
        })
    return out


def arxiv_sweep(http: Http, themes: list[dict], months: int, per_q: int,
                max_queries: int | None) -> list[dict]:
    since = (dt.date.today() - dt.timedelta(days=int(months * 30.5))).isoformat()
    recs: list[dict] = []
    n = 0
    for th in themes:
        for q in th["queries"]:
            if max_queries is not None and n >= max_queries:
                return recs
            n += 1
            sq = arxiv_query_string(q)
            r = http.get(ARXIV, {"search_query": sq, "sortBy": "submittedDate",
                                 "sortOrder": "descending", "max_results": per_q})
            if r is None or r.status_code != 200:
                continue
            try:
                hits = parse_arxiv_feed(r.text)
            except ET.ParseError as e:
                log(f"arXiv parse error for {q!r}: {e}")
                continue
            kept = [h for h in hits if h["pub_date"] >= since]
            for h in kept:
                h["themes"].add(th["id"])
                h["queries"].add(q)
                h["found_via"].add("arxiv_recent")
            recs.extend(kept)
            log(f"arXiv {q!r}: {len(hits)} hits, {len(kept)} since {since}")
    return recs


# --------------------------------------------------------------------------- S2

def s2_enrich(http: Http, recs: list[dict], api_key: str | None, limit: int) -> int:
    ids, idx = [], []
    ordered = sorted(recs, key=lambda r: -int(r["cited_by_count"] or 0))
    for r in ordered:
        if len(ids) >= limit:
            break
        if r["doi"] and not r["doi"].startswith("10.48550/"):
            ids.append(f"DOI:{r['doi']}")
        elif r["arxiv_id"]:
            ids.append(f"ARXIV:{r['arxiv_id']}")
        else:
            continue
        idx.append(r)
    headers = {"x-api-key": api_key} if api_key else None
    done = 0
    for k in range(0, len(ids), 400):
        resp = http.get(S2_BATCH, {"fields": "tldr,influentialCitationCount"},
                        method="POST", json_body={"ids": ids[k:k + 400]}, headers=headers,
                        tries=4)
        if resp is None or resp.status_code != 200:
            log("Semantic Scholar batch failed; skipping enrichment for this chunk")
            continue
        for rec, item in zip(idx[k:k + 400], resp.json()):
            if not item:
                continue
            rec["s2_tldr"] = ((item.get("tldr") or {}).get("text") or "")
            rec["s2_influential_citations"] = item.get("influentialCitationCount", "")
            done += 1
    return done


# --------------------------------------------------------------------------- dedup

def _better(a: dict, b: dict) -> bool:
    """True if a should be kept over b."""
    ka = (bool(a["doi"]) and not a["doi"].startswith("10.48550/"), bool(a["openalex_id"]),
          int(a["cited_by_count"] or 0), len(a["abstract"]))
    kb = (bool(b["doi"]) and not b["doi"].startswith("10.48550/"), bool(b["openalex_id"]),
          int(b["cited_by_count"] or 0), len(b["abstract"]))
    return ka > kb


def _merge(keep: dict, drop: dict) -> dict:
    for f in ("themes", "queries", "found_via"):
        keep[f] = set(keep[f]) | set(drop[f])
    for f in ("arxiv_id", "doi", "abstract", "openalex_id", "first_author", "topics"):
        if not keep[f] and drop[f]:
            keep[f] = drop[f]
    keep["cited_by_count"] = max(int(keep["cited_by_count"] or 0),
                                 int(drop["cited_by_count"] or 0))
    keep["_refs"] = keep.get("_refs") or drop.get("_refs") or []
    return keep


def dedupe(recs: Iterable[dict]) -> list[dict]:
    """Union-find style merge on openalex id, DOI, arXiv id, normalized title+year."""
    kept: list[dict] = []
    index: dict[str, int] = {}

    def keys(r: dict) -> list[str]:
        ks = []
        if r["openalex_id"]:
            ks.append("oa:" + r["openalex_id"])
        if r["doi"]:
            ks.append("doi:" + r["doi"])
        if r["arxiv_id"]:
            ks.append("ax:" + r["arxiv_id"])
            ks.append("doi:10.48550/arxiv." + r["arxiv_id"])
        nt = norm_title(r["title"])
        if len(nt) > 15:
            ks.append(f"t:{nt}")  # title alone: preprint and venue versions differ in year
        return ks

    for r in recs:
        ks = keys(r)
        hit = next((index[k] for k in ks if k in index), None)
        if hit is None:
            kept.append(r)
            pos = len(kept) - 1
        else:
            cur = kept[hit]
            if _better(r, cur):
                kept[hit] = _merge(r, cur)
            else:
                kept[hit] = _merge(cur, r)
            pos = hit
        for k in keys(kept[pos]) + ks:
            index[k] = pos
    return kept


# --------------------------------------------------------------------------- main

def resolve_seed(oa: OpenAlex, seed: dict) -> tuple[dict | None, str]:
    tried = []
    if seed.get("doi"):
        tried.append("https://doi.org/" + norm_doi(seed["doi"]))
    if seed.get("arxiv"):
        tried.append("https://doi.org/10.48550/arXiv." + seed["arxiv"])
    for ident in tried:
        w = oa.work(ident)
        if w and w.get("id"):
            return w, f"id:{ident}"
    if seed.get("title"):
        cand = oa.works("title.search:" + re.sub(r"[,:|]", " ", seed["title"]), n=5)
        cand.sort(key=lambda w: -title_similarity(w.get("display_name") or "", seed["title"]))
        if cand and title_similarity(cand[0].get("display_name") or "", seed["title"]) > 0.85:
            return cand[0], "title_search"
    return None, "unresolved"


def run(args: argparse.Namespace) -> int:
    qcfg = yaml.safe_load((ROOT / "config/lit_queries.yaml").read_text())
    scfg = yaml.safe_load((ROOT / "config/seed_papers.yaml").read_text())
    d = qcfg["defaults"]
    year = int(d["from_year"])
    yfilt = f"publication_year:>{year - 1}"
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    oa_key, mailto = get_key("OPENALEX_API_KEY"), get_key("OPENALEX_MAILTO")
    s2_key = get_key("S2_API_KEY")
    http_oa = Http(0.12 if oa_key else 0.25, args.dry_run)
    oa = OpenAlex(http_oa, oa_key, mailto)

    recs: list[dict] = []
    nq = 0
    # 1. searches
    for th in qcfg["themes"]:
        for q in th["queries"]:
            if args.max_queries is not None and nq >= args.max_queries:
                break
            nq += 1
            for sort, n, via in ((None, d["per_query_relevance"], "search_relevance"),
                                 ("cited_by_count:desc", d["per_query_cited"], "search_cited")):
                ws = oa.works(yfilt, search=q, sort=sort, n=int(n))
                recs.extend(oa_record(w, theme=th["id"], query=q, via=via) for w in ws)
            log(f"OpenAlex {q!r}: total raw so far {len(recs)}")

    # 2. seeds, one hop
    seed_rows = []
    exp = scfg.get("expand", {})
    for s in scfg["seeds"][: args.max_seeds]:
        w, how = resolve_seed(oa, s)
        if not w:
            seed_rows.append({"expected_title": s.get("title", ""), "arxiv": s.get("arxiv", ""),
                              "doi": s.get("doi", ""), "resolved_by": how, "openalex_id": "",
                              "resolved_title": "", "title_match": "", "n_citers": 0,
                              "n_refs": 0})
            log(f"seed unresolved: {s.get('title')}")
            continue
        sid = w["id"].rsplit("/", 1)[-1]
        label = s.get("arxiv") or norm_doi(s.get("doi")) or sid
        seed_rec = oa_record(w, theme="seed", via=f"seed:{label}")
        recs.append(seed_rec)
        citers = oa.works(f"cites:{sid},{yfilt}", sort="cited_by_count:desc",
                          n=int(exp.get("citers_per_seed", 60)))
        recs.extend(oa_record(c, via=f"cites_seed:{label}") for c in citers)
        refs = []
        if exp.get("references", True) and w.get("referenced_works"):
            refs = oa.by_ids(w["referenced_works"])
            refs = [r for r in refs if int(r.get("publication_year") or 0) >= year]
            recs.extend(oa_record(r, via=f"ref_of_seed:{label}") for r in refs)
        sim = title_similarity(w.get("display_name") or "", s.get("title", ""))
        seed_rows.append({"expected_title": s.get("title", ""), "arxiv": s.get("arxiv", ""),
                          "doi": s.get("doi", ""), "resolved_by": how, "openalex_id": sid,
                          "resolved_title": w.get("display_name") or "",
                          "title_match": f"{sim:.2f}", "n_citers": len(citers),
                          "n_refs": len(refs)})
        log(f"seed {label}: {how}, match {sim:.2f}, {len(citers)} citers, {len(refs)} refs")

    # 3. arXiv gap-fill
    http_ax = Http(3.1, args.dry_run)
    if not args.no_arxiv:
        recs.extend(arxiv_sweep(http_ax, qcfg["themes"], int(d["arxiv_months"]),
                                int(d["arxiv_per_query"]), args.max_queries))

    n_raw = len(recs)
    papers = dedupe(recs)
    log(f"dedup: {n_raw} raw -> {len(papers)} unique")

    # 5. S2 enrichment
    http_s2 = Http(1.1 if s2_key else 3.5, args.dry_run)
    n_s2 = 0
    if not args.no_s2 and papers:
        n_s2 = s2_enrich(http_s2, papers, s2_key, args.s2_limit)
        log(f"Semantic Scholar: enriched {n_s2}")

    papers.sort(key=lambda r: (-int(r["cited_by_count"] or 0), r["title"]))
    with open(out_dir / "papers.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        wr.writeheader()
        for r in papers:
            row = dict(r)
            for k in ("themes", "queries", "found_via"):
                row[k] = "; ".join(sorted(r[k]))
            wr.writerow(row)
    if seed_rows:
        with open(out_dir / "seed_resolution.csv", "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, fieldnames=list(seed_rows[0].keys()))
            wr.writeheader()
            wr.writerows(seed_rows)
    meta = {
        "run_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "from_year": year,
        "queries_run": nq,
        "seeds": len(seed_rows),
        "seeds_resolved": sum(1 for s in seed_rows if s["openalex_id"]),
        "raw_records": n_raw,
        "unique_records": len(papers),
        "s2_enriched": n_s2,
        "http_calls": {"openalex": http_oa.calls, "arxiv": http_ax.calls, "s2": http_s2.calls},
        "http_errors": {"openalex": http_oa.errors, "arxiv": http_ax.errors,
                        "s2": http_s2.errors},
        "key_tiers": {"openalex_api_key": bool(oa_key), "openalex_mailto": bool(mailto),
                      "s2_api_key": bool(s2_key)},
    }
    (out_dir / "run_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    log(json.dumps(meta))
    if not papers and not args.dry_run:
        log("no records retrieved; failing so CI shows it")
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--out-dir", default="raw")
    ap.add_argument("--no-arxiv", action="store_true")
    ap.add_argument("--no-s2", action="store_true")
    ap.add_argument("--s2-limit", type=int, default=1200,
                    help="enrich at most this many records (most-cited first)")
    ap.add_argument("--max-queries", type=int, default=None, help="for smoke tests")
    ap.add_argument("--max-seeds", type=int, default=None, help="for smoke tests")
    ap.add_argument("--dry-run", action="store_true", help="print requests, fetch nothing")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
