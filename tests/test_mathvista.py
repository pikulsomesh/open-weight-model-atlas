"""MathVista runner (mathvista/): image request and clean-up of the extraction model's reply."""
import base64
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from mathvista.merge import clean  # noqa: E402
from mathvista.run import chat_body  # noqa: E402


def test_image_goes_first_with_its_own_type():
    png = base64.b64encode(b"\x89PNG\r\n\x1a\n" + b"0" * 20).decode()
    image, text = chat_body(png, "How many?")["messages"][0]["content"]
    assert image["image_url"]["url"].startswith("data:image/png;base64,")
    assert text["text"] == "How many?"
    jpg = base64.b64encode(b"\xff\xd8\xff" + b"0" * 20).decode()
    assert "image/jpeg" in chat_body(jpg, "?")["messages"][0]["content"][0]["image_url"]["url"]


def test_clean_drops_the_label_and_later_lines():
    assert clean("Extracted answer: 14\n\nbecause") == "14"
    assert clean("**Extracted answer:** B") == "B"
    assert clean(" 1.45 ") == "1.45"
    assert clean("") == ""
