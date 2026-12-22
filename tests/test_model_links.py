import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from build_model_links import TOP, build_links, claimed_languages  # noqa: E402


def rec(mid, base=None, family="f", params=1e9, score=None, role="edge", released="2026-01-01", method="none"):
    return {"model_id": mid, "base_model": base, "family": family, "params_total": params, "license_tier": "A",
            "sub_area": "text.chat", "role": role, "release_date": released, "quant_method": method,
            "norm_score": {"text.chat": {"value": score, "evidence_level": "PUBLISHED"}}}


def ids(rows):
    return [r[0] for r in rows]


def test_base_chain_derived_and_siblings():
    links = build_links([
        rec("o/base"), rec("o/chat", base="o/base", score=80), rec("x/tune", base="o/chat", family="x"),
        rec("o/chat", base="o/base", method="gguf"),  # a second file of the same model adds nothing
        rec("o/big", params=9e9), rec("o/small", params=1e8), rec("o/huge", params=1e8, role="reference"),
    ])
    assert ids(links["x/tune"]["base"]) == ["o/chat", "o/base"]
    assert links["o/chat"]["derived"]["n"] == 1
    # Siblings leave out the base model already listed; edge models by size, larger comparison models last.
    assert ids(links["o/chat"]["siblings"]["top"]) == ["o/small", "o/big", "o/huge"]
    assert "siblings" not in links["x/tune"]


def test_self_base_loops_and_outside_base():
    links = build_links([rec("a/self", base="a/self", family="a"), rec("b/one", base="b/two", family="b1"),
                         rec("b/two", base="b/one", family="b2"), rec("c/x", base="gone/model", family="c")])
    assert "a/self" not in links
    assert ids(links["b/one"]["base"]) == ["b/two"]
    assert links["c/x"]["base"] == [["gone/model"]]


def test_features_are_passed_on():
    links = build_links([rec("a/x", family=None)], {"a/x": {"tools": True}, "gone/y": {"tools": True}})
    assert links == {"a/x": {"features": {"tools": True}}}


def test_languages_say_where_they_were_claimed():
    got = claimed_languages({"names": {"en": "English", "de": "German"}, "models": {
        "a/listed": {"l": ["en"], "s": ["de"]}, "a/text": {"s": ["de"]}, "a/base": {"b": ["en"]}, "a/vague": {"m": 1}}})
    assert got == {"a/listed": {"names": ["English", "German"], "from": "listed"},
                   "a/text": {"names": ["German"], "from": "text"}, "a/base": {"names": ["English"], "from": "base"}}
    assert build_links([rec("a/text", family=None)], languages=got) == {"a/text": {"languages": got["a/text"]}}


def test_long_lists_are_cut_but_counted():
    links = build_links([rec("o/base")] + [rec(f"x/{i:02d}", base="o/base", family=str(i), score=i or None) for i in range(20)])
    d = links["o/base"]["derived"]
    assert d["n"] == 20 and len(d["top"]) == TOP and "x/00" not in ids(d["top"])
