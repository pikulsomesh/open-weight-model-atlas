"""Reading human languages from model cards (tools/language_claims.py). No network."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import language_claims as lc  # noqa: E402


def test_codes():
    want = {"en": "en", "pt-BR": "pt", "zho_Hans": "zh", "English": "en", "jp": "ja", "cmn": "zh", "nb": "no",
            "zh-HK": "yue", "swh_Latn": "sw", "no": "no", "code": None, "multilingual": None, "zxx": None, "": None}
    assert {k: lc.code_of(k) for k in want} == want
    assert lc.name_of("el") == "Greek" and lc.name_of("de") == "German"


def test_metadata_block():
    got = lc.read_card("---\nlanguage:\n- en\n- no\n- multilingual\nlicense: mit\n---\nHello\n")
    assert got == {"listed": ["en", "no"], "multilingual": True}
    assert lc.read_card("---\nlanguage: hi\n---\n")["listed"] == ["hi"]
    # broken YAML elsewhere in the block does not lose the language field
    assert lc.read_card("---\nlanguage:\n- fr\nx: [a\n---\n")["listed"] == ["fr"]


def test_text_claims():
    def stated(t):
        return lc.read_card(t).get("stated", [])
    assert stated("- **Language(s) (NLP):** English, Hindi\n") == ["en", "hi"]
    assert stated("## Supported Languages\n\n| Code | Name |\n|---|---|\n| pl | Polish |\n| sw | Swahili |\n") == ["pl", "sw"]
    assert stated("A model fine-tuned for speech recognition in Portuguese.\n") == ["pt"]
    assert stated("This repository contains the **Chinese, Min Nan (nan)** language text-to-speech model.\n") == ["nan"]
    assert stated("Trained on 87% code and 13% text in both English and Chinese.\n") == ["en", "zh"]
    assert stated("| **Transcription-ready (19 locales)** | Supported: English, Dutch |\n") == ["en", "nl"]
    assert stated("This model exclusively caters to English texts.\n") == ["en"]
    assert lc.read_card("- `my-model-2`: supports Thai.\n", "org/My-Model-2")["stated"] == ["th"]
    assert stated("支持中文和英文\n") == ["zh", "en"]
    assert lc.read_card("It supports 99 languages.\n") == {"count": 99}


def test_text_non_claims():
    for t in ("Evaluated on the German benchmark, with the best accuracy.\n",
              "It does not support Arabic.\n",
              "French users wrote to us.\n",
              "Supports 40 programming languages.\n",
              "```\nlanguage = 'Spanish'  # supported\n```\n",
              "* Excluding Chinese language.\n",
              "We advise users to write their instructions in English.\n",
              "| Languages | English | German, English | French |\n",
              "- [`other-model-2-base` : a German-English bilingual model.\n",
              "| Other-ASR-1.7B | Supported languages: Hindi |\n",
              "## Results by language\n\n| Greek | 12.1 |\n"):
        assert lc.read_card(t) == {}, t


def test_odd_cards_do_not_crash():
    for t in ("", "---\n---\n", "## \n\n#\n**  **\n", "---\nlanguage:\n---\n", "---\nlanguage: {a: 1}\nmodel-index: x\n---\n",
              "---\n- a\n---\nEnglish\n", "---\nmodel-index:\n- results:\n  - dataset: x\n  - null\n---\n"):
        assert lc.read_card(t) == {}, t


def test_card_tests():
    def one(cfg, typ="mozilla-foundation/common_voice_11_0"):
        return {"model-index": [{"results": [{"dataset": {"name": "Common Voice", "type": typ, "config": cfg},
                                              "metrics": [{"type": "wer", "value": 12.5}]}]}]}
    assert lc.card_tests(one("hi")) == [{"lang": "hi", "dataset": "Common Voice", "metric": "wer", "value": 12.5}]
    assert lc.card_tests(one("zh-CN"))[0]["lang"] == "zh"
    assert lc.card_tests(one("de-en")) == [] and lc.card_tests(one("default")) == [] and lc.card_tests(one("all")) == []


def test_build_keeps_evidence_apart():
    models = {"a/m": {"base": None, "subs": {"text.chat"}, "metrics": {"ifeval"}, "role": "edge"},
              "a/ft": {"base": "a/m", "subs": {"text.chat"}, "metrics": set(), "role": "edge"},
              "a/none": {"base": None, "subs": {"text.chat"}, "metrics": {"lmarena_text"}, "role": "edge"}}
    d = lc.build(models, {"a/m": {"read": "x", "listed": ["fr"], "stated": ["fr", "de"]}, "a/ft": {"read": "x"}})
    assert d["models"] == {"a/m": {"l": ["fr"], "s": ["de"], "t": {"en": "atlas"}}, "a/ft": {"b": ["fr", "de"]}}
    assert "| text.chat | 3 | 1 (33%) | 0 (0%) | 1 (33%) |" in lc.report(models, d, {}, "2026-12-22")
