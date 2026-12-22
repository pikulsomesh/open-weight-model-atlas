import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from fetch_model_features import features  # noqa: E402


def entry(tpl=None, tags=(), **card):
    return {"config": {"tokenizer_config": {"chat_template": tpl}} if tpl else {}, "tags": list(tags), "cardData": card}


def test_tools_come_from_template_code_not_prompt_text():
    assert features(entry("{% if tools %}{{ tools | tojson }}{% endif %}"))["tools"] is True
    assert features(entry("{{ 'You may use tools' }}{{ messages[0].content }} tools"))["tools"] is False
    f = features(entry())
    assert f["tools"] is None and f["from"] == {}
    assert features(entry(tags=["function-calling"]))["from"] == {"tools": "tags"}


def test_thinking_json_and_languages():
    assert features(entry("{% if enable_thinking %}<think>{% endif %}"))["thinking"] == "switch"
    assert features(entry("<think>{{ messages }}"))["thinking"] == "yes"
    assert features(entry("{{ messages }}"))["thinking"] is None
    assert features(entry("{{ messages }}"))["json"] is None
    assert features(entry("{% if response_format %}{% endif %}"))["json"] is True
    assert features(entry(language="en"))["languages"] == ["en"]


def test_named_templates_and_gguf_fallback():
    named = entry([{"name": "default", "template": "{{ messages }}"}, {"name": "tool_use", "template": "{{ tools }}"}])
    assert features(named)["tools"] is True
    assert features({"gguf": {"chat_template": "{{ tools }}"}})["tools"] is True
