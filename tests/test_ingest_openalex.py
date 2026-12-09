"""Offline tests for the literature sweep helpers (no network)."""
from pipeline.ingest_openalex import (arxiv_query_string, dedupe, find_arxiv_id,
                                      oa_record, parse_arxiv_feed, reconstruct_abstract)


def _rec(**kw):
    base = dict(openalex_id="", doi="", arxiv_id="", title="", year=2024, pub_date="",
                venue="", type="", cited_by_count=0, first_author="", n_authors=0,
                topics="", themes=set(), queries=set(), found_via=set(), url="",
                s2_tldr="", s2_influential_citations="", abstract="", _refs=[])
    base.update(kw)
    return base


def test_reconstruct_abstract():
    assert reconstruct_abstract({"world": [1], "hello": [0], "again": [2]}) == "hello world again"
    assert reconstruct_abstract(None) == ""


def test_find_arxiv_id():
    assert find_arxiv_id("10.48550/arxiv.2402.17764") == "2402.17764"
    assert find_arxiv_id(None, "https://arxiv.org/abs/2306.00978v3") == "2306.00978"
    assert find_arxiv_id("10.1145/123") == ""


def test_dedupe_preprint_and_venue_versions():
    pre = _rec(arxiv_id="2210.17323", doi="10.48550/arxiv.2210.17323", title="GPTQ: Accurate PTQ",
               year=2022, themes={"quant_eval"}, found_via={"arxiv_recent"})
    pub = _rec(openalex_id="W1", doi="10.1000/iclr.1", title="GPTQ: accurate PTQ", year=2023,
               cited_by_count=900, themes={"seed"}, found_via={"seed:2210.17323"})
    out = dedupe([pre, pub])
    assert len(out) == 1
    r = out[0]
    assert r["doi"] == "10.1000/iclr.1" and r["arxiv_id"] == "2210.17323"
    assert r["themes"] == {"quant_eval", "seed"} and r["cited_by_count"] == 900


def test_dedupe_keeps_distinct():
    assert len(dedupe([_rec(openalex_id="W1", title="Paper number one here"),
                       _rec(openalex_id="W2", title="Another different paper")])) == 2


def test_oa_record_minimal():
    w = {"id": "https://openalex.org/W9", "doi": "https://doi.org/10.48550/arXiv.2402.17764",
         "display_name": "The Era of 1-bit LLMs", "publication_year": 2024,
         "abstract_inverted_index": {"hi": [0]}, "authorships": [{"author": {"display_name": "A B"}}]}
    r = oa_record(w, theme="quant_eval", query="q", via="search_relevance")
    assert r["openalex_id"] == "W9" and r["arxiv_id"] == "2402.17764" and r["venue"] == "arXiv"
    assert r["first_author"] == "A B" and r["abstract"] == "hi"


def test_arxiv_parse_and_query():
    xml = """<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
    <entry><id>http://arxiv.org/abs/2501.00001v2</id><published>2025-01-02T00:00:00Z</published>
    <title>A  Title</title><summary>Abs text</summary><author><name>X Y</name></author></entry>
    </feed>"""
    (r,) = parse_arxiv_feed(xml)
    assert r["arxiv_id"] == "2501.00001" and r["title"] == "A Title" and r["year"] == 2025
    assert arxiv_query_string("GGUF quantization of the llama.cpp") == \
        "all:GGUF AND all:quantization AND all:llama.cpp"
