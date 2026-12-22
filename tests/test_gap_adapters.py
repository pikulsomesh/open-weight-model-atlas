"""Leaderboard adapters for the v1 gap sub-areas (no network: a stub returns fixed pages)."""
import json

from pipeline import ingest_benchmarks as ib


class Stub:
    def __init__(self, body):
        self.body = body

    def get(self, url, **_):
        return self.body.encode()

    def get_json(self, url, **_):
        return json.loads(self.body)


def src(sid, metric, **kw):
    return {"id": sid, "url": "u", "data_url": "d", "canonical_settings": {metric: "CANON"}, **kw}


def test_ruler_row_and_author_mark():
    md = ("|Models|Claimed Length|Effective Length|4K|8K|16K|32K|64K|128K|Avg.|\n"
          "[Qwen3-8B*](https://huggingface.co/Qwen/Qwen3-8B) (8B)|128K|64K|96.3|96.0|91.8|91.2|82.1|77.4|89.1|TBD|TBD|\n"
          "|[Llama3.1](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct) (8B)|128K|32K|95.5|93.8|91.6|87.4|84.7|77.0|88.3|x|y|\n")
    rows = ib.adapter_ruler(Stub(md), src("ruler", "ruler_128k", aliases={
        "meta-llama/Meta-Llama-3.1-8B-Instruct": "meta-llama/Llama-3.1-8B-Instruct"}))
    assert [(r["match_hint"], round(r["value"], 3)) for r in rows] == [
        ("Qwen/Qwen3-8B", 0.774), ("meta-llama/Llama-3.1-8B-Instruct", 0.77)]
    assert rows[0]["settings"].startswith("CANON;") and rows[1]["settings"] == "CANON"
    assert rows[0]["source_model"] == "Qwen3-8B (8B)"


def test_longbench_best_run_and_link():
    page = ('<tr><td>1</td><td><b><a href="https://huggingface.co/THUDM/glm-4-9b-chat">GLM-4-9B'
            '<p>Z.ai</p></a></b></td><td>9B</td><td>128k</td><td>2024-06-05</td><td>30.2</td><td>30.8</td>'
            '<td>1</td></tr>'
            '<tr><td></td><td><a href="x">Human</a></td><td>N/A</td><td>N/A</td><td>N/A</td><td>53.7</td><td>53.7</td><td>1</td></tr>')
    rows = ib.adapter_longbench_v2(Stub(page), src("longbench_v2", "longbench_v2", aliases={
        "THUDM/glm-4-9b-chat": "zai-org/glm-4-9b-chat-hf"}))
    assert len(rows) == 1
    r = rows[0]
    assert r["match_hint"] == "zai-org/glm-4-9b-chat-hf" and round(r["value"], 3) == 0.308
    assert r["settings"] == "CANON; with CoT"


def test_mmau_skips_baselines_and_uses_test_avg():
    board = {"leaderboardData": [
        {"info": {"name": "Random Guess", "size": "-", "type": "random_guess"}, "Avg": {"Test": "25.9"}},
        {"info": {"name": "Gemma 3n", "size": "4B", "type": "open_access"}, "Avg": {"Test-mini": "58.00", "Test": "55.20"}}]}
    rows = ib.adapter_mmau(Stub(json.dumps(board)), src("mmau", "mmau", aliases={"Gemma 3n (4B)": "google/gemma-3n-E4B-it"}))
    assert [(r["match_hint"], round(r["value"], 3)) for r in rows] == [("google/gemma-3n-E4B-it", 0.552)]


def test_omnidocbench_joins_weights_table_and_aliases():
    page = ("<table><tr><td>Model Name</td><td>Methods</td><td>Size</td><td>Overall&#x2191;</td><td>TextEdit</td></tr>"
            "<tr><td>GLM-OCR</td><td>Specialized VLMs</td><td>0.9B</td><td>95.22</td><td>0.044</td></tr>"
            "<tr><td>dots.ocr</td><td>Specialized VLMs</td><td>3B</td><td>90.77</td><td>0.048</td></tr>"
            "<tr><td>Marker</td><td>Pipeline Tools</td><td>-</td><td>78.44</td><td>0.157</td></tr></table>"
            "<table><tr><th>Model Name</th><th>Official Website</th><th>Evaluation Version/Model Weights</th></tr>"
            '<tr><td>GLM-OCR</td><td>x</td><td><a href="https://huggingface.co/zai-org/GLM-OCR">w</a></td></tr>'
            '<tr><td>dots.ocr</td><td>x</td><td><a href="https://huggingface.co/rednote-hilab/dots.ocr">w</a></td></tr>'
            '<tr><td>Marker</td><td>x</td><td>1.8.2</td></tr></table>')
    rows = ib.adapter_omnidocbench(Stub(page), src("omnidocbench", "omnidocbench", aliases={"dots.ocr": "dots-studio/dots.ocr"}))
    assert [(r["source_model"], r["match_hint"], round(r["value"], 4)) for r in rows] == [
        ("GLM-OCR", "zai-org/GLM-OCR", 0.9522), ("dots.ocr", "dots-studio/dots.ocr", 0.9077), ("Marker", None, 0.7844)]
    assert rows[0]["settings"] == "CANON" and rows[0]["evidence_level"] == "PUBLISHED"
    assert ib.adapter_omnidocbench(Stub("<p>moved</p>"), src("omnidocbench", "omnidocbench")) == []


def test_roboflow_coco_alias_and_changed_checkpoint():
    def r(name, n, v):
        return {"metadata": {"model": name, "param_count": n, "run_date": "2025-07-01T00:00:00+00:00",
                             "run_parameters": {"imgsz": 640, "conf": 0.001}}, "map50_95": v}
    page = "const results = " + json.dumps([r("D-FINE-S", 10, 0.485), r("RF-DETR-B", 99, 0.53), r("yolo11n", 2, 0.385)]) + ";"
    rows = ib.adapter_roboflow_coco(Stub(page), src(
        "roboflow_coco", "coco_box_map", aliases={"D-FINE-S": "a/s", "RF-DETR-B": "a/b"}, alias_params={"RF-DETR-B": 32}))
    assert [r["match_hint"] for r in rows] == ["a/s", None, None]
    assert rows[0]["settings"] == "CANON; imgsz 640; conf 0.001" and rows[0]["as_of"] == "2025-07-01"
