"""MathVista runner (mathvista/): image request and clean-up of the extraction model's reply."""
import base64
import json
import sys
from pathlib import Path

import pytest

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


def test_judge_parts_are_joined_without_starting_the_judge(tmp_path, monkeypatch):
    """Answers read in the judge jobs give the final tables; every reply is read exactly once."""
    pytest.importorskip("openpyxl")
    import pandas as pd

    from mathvista import merge

    rows = [{"index": i, "question_type": "free_form", "answer": "7", "answer_option": ""} for i in range(5)]
    src = tmp_path / "all" / "x"
    src.mkdir(parents=True)
    (src / "run_config.json").write_text(json.dumps({
        "model_id": "a/m", "file": "m.gguf", "repo": "r", "revision": "1", "mmproj": "p", "llama_ref": "b", "run_url": "u"}))
    (src / "predictions.jsonl").write_text("".join(
        json.dumps({"index": i, "prediction": "" if i == 4 else f"it is {7 if i else 8}", "error": "", "s": 1.0}) + "\n"
        for i in range(5)))
    asked = []

    class Scorer:
        @staticmethod
        def MathVista_auxeval(judge, row):
            asked.append(row["index"])
            return {"log": "Succeed", "res": row["prediction"][-1]}

        @staticmethod
        def post_check(row, prefetch=False):
            return row["res"] == row["answer"]

        @staticmethod
        def MathVista_acc(path):
            df = pd.read_excel(path)
            return pd.DataFrame([{"Task&Skill": "Overall", "acc": 100 * df["correct"].mean(), "prefetch_rate": 0.0}])

    monkeypatch.setattr(merge, "harness", lambda _: Scorer)
    monkeypatch.setattr(merge, "load_rows", lambda _: rows)
    monkeypatch.chdir(tmp_path)

    def run(*args):
        monkeypatch.setattr("sys.argv", ["merge.py", "vek", str(tmp_path / "all"), *args, "--server", "none"])
        assert merge.main() == 0

    for k in range(2):
        run("judged/mv", "--judge-part", f"{k}/2")
    assert sorted(asked) == [0, 1, 2, 3]
    run("out/mv", "--judged", "judged")
    assert len(asked) == 4
    table = pd.read_csv("out/mv.csv")
    assert table["accuracy"].tolist() == [0.6] and table["n"].tolist() == [5]
