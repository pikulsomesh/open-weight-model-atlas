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


def test_open_asr_reads_public_table_and_flags_changed_sets():
    def cell(repo, tag=""):
        return f'<a target="_blank" href="https://huggingface.co/{repo}" style="x">{repo}</a> <span title="Open weights">o</span>{tag}'
    heads = ["Rank", "Rank Δ", "model", "Average WER ⬇️", "RTFx ⬆️️", "VoiceCodeBench Entity Match ⬆️", "AMI-Cleaned", "SPGISpeech", "Private (scripted)"]
    data = [[1, "—", '<a href="https://x.com/">x/api</a>', 4.4, None, 84, 1, 1, 1],
            [2, "—", cell("a/big", '<span title="Ensemble: combines multiple models">e</span>'), 4.71, 9, 80, 1, 1, 1],
            [3, "—", cell("b/none"), None, 9, 80, 1, 1, 1]]
    cfg = {"components": [{"type": "markdown", "props": {"value": "t"}},
                          {"type": "dataframe", "props": {"value": {"headers": ["Rank", "Model", "Average WER ⬇️"], "data": []}}},
                          {"type": "dataframe", "props": {"value": {"headers": heads, "data": data}}}]}
    rows = ib.adapter_open_asr(Stub(json.dumps(cfg)), src("open_asr", "open_asr_wer"))
    assert [(r["source_model"], r["match_hint"], round(r["value"], 4)) for r in rows] == [("x/api", None, 0.044), ("a/big", "a/big", 0.0471)]
    assert rows[1]["settings"].endswith("average WER; AMI-Cleaned, SPGISpeech, Private (scripted)")
    assert json.loads(rows[1]["extra"]) == {"weights": "Open", "ensemble": True}


def test_paper_table_rows_are_canonical_and_dated():
    s = next(x for x in ib.load_config("sources.yaml")["sources"] if x["id"] == "gruber_rerank_2026")
    rows = ib.adapter_paper_table(None, s)
    assert len(rows) == len({r["match_hint"] for r in rows}) == 6
    assert all(r["settings"] == s["canonical_settings"]["beir8_ndcg10"] and r["as_of"] == "2026-11-25" for r in rows)


def test_partial_reread_keeps_the_snapshot_ingest_date(tmp_path, monkeypatch):
    import pandas as pd
    monkeypatch.setattr(ib, "RAW", tmp_path)
    monkeypatch.setattr(ib, "raw_ingest_date", lambda: "2026-01-02")
    monkeypatch.setattr(ib, "load_config", lambda _: {"sources": [{"id": "s", "adapter": "x"}]})
    made = [ib.row(source="s", source_model="a", metric="m", value=1.0, as_of=ib.today()),
            ib.row(source="s", source_model="b", metric="m", value=1.0, as_of="2025-05-05")]
    monkeypatch.setitem(ib.ADAPTERS, "x", lambda http, src: made)
    pd.DataFrame([ib.row(source="old", source_model="c", metric="m", value=1.0, as_of="2025-01-01")]).to_parquet(tmp_path / "benchmarks.parquet")
    monkeypatch.setattr("sys.argv", ["x", "--only", "s", "--append"])
    assert ib.main() == 0
    df = pd.read_parquet(tmp_path / "benchmarks.parquet").set_index("source_model")["as_of"]
    assert df.to_dict() == {"c": "2025-01-01", "a": "2026-01-02", "b": "2025-05-05"}


def test_source_dates_counts_what_a_fresh_read_adds():
    import pandas as pd

    from tools.source_dates import compare
    cols = ["source_model", "metric", "settings", "value"]
    old = pd.DataFrame([["a", "m", "s; 95% CI [1, 2]; votes 3", 1.0], ["b", "m", "s", 2.0], ["c", "m", None, 3.0]], columns=cols)
    new = pd.DataFrame([["a", "m", "s; 95% CI [1, 3]; votes 4", 1.0], ["b", "m", "s", 2.5], ["d", "m", "s", 4.0]], columns=cols)
    assert compare(old, new) == {"rows": 3, "models": 3, "new_rows": 1, "new_models": ["d"], "changed": 1, "gone": 1}


def test_roboflow_reads_the_newer_file_without_repeating_runs():
    import json

    def body(*rows):
        return ("const results = " + json.dumps([{"map50_95": v, "metadata": {"model": m, "param_count": n, "run_parameters": p}}
                                                 for m, n, v, p in rows]) + ";").encode()
    files = {"old": body(("RT-DETRv1 r18vd", 21, 0.464, {"conf": 0}), ("RF-DETR-L", 135, 0.59, {}), ("RT-DETRv2-M*", 33, 0.499, {})),
             "new": body(("RT-DETR-R18", 21, 0.464, {"conf": 0}), ("RF-DETR-L", 34, 0.563, {"conf": None}), ("RT-DETRv2-M*", 38, 0.519, {}))}
    src = {"id": "roboflow_coco", "url": "u", "data_url": "old", "more_data_urls": ["new", "missing"],
           "aliases": {"RF-DETR-L": "r/large", "RT-DETRv2-M*": "p/r34"}, "alias_params": {"RF-DETR-L": 34, "RT-DETRv2-M*": 33},
           "canonical_settings": {"coco_box_map": "c"}}
    http = type("H", (), {"get": lambda self, u: files.get(u)})()
    out = ib.adapter_roboflow_coco(http, src)
    assert [(r["source_model"], r["match_hint"], r["value"]) for r in out if r["match_hint"]] == [
        ("RT-DETRv2-M*", "p/r34", 0.499), ("RF-DETR-L", "r/large", 0.563)]
    assert len(out) == 5 and out[3]["settings"] == "c"


def test_openvlm_adds_only_open_models_missing_from_the_old_table(monkeypatch):
    src = {"id": "openvlm", "url": "old", "data_url": "d",
           "feeds": [{"benchmark": "MMMU_VAL", "field": "Overall", "metric": "mmmu_val"},
                     {"benchmark": "OCRBench", "field": "Final Score", "metric": "ocrbench"}],
           "canonical_settings": {"mmmu_val": "c1", "ocrbench": "c2"},
           "newer_table": {"url": "new", "index_url": "i", "index_body": {}, "files_url": "f/"}}
    old = {"time": "20250917132916", "results": {"A-1": {"META": {"OpenSource": "Yes", "Method": ["A-1", "l/a"]}, "MMMU_VAL": {"Overall": 50.0}}}}

    class Reply:
        def __init__(self, body):
            self.json, self.raise_for_status = (lambda: body), (lambda: None)
    months = {"data": [{"updateTime": "2026-05-26", "fileName": "may"}, {"updateTime": "2026-09-03", "fileName": "sep"}]}
    table = {"Main": [{"Method": ["a 1", "l/a"], "OpenSource": "Yes", "MMMU_VAL": 50.0},
                      {"Method": ["B", "l/b"], "OpenSource": "Yes", "MMMU_VAL": 60.0, "OCRBench": 900},
                      {"Method": ["C", "l/c"], "OpenSource": "No", "MMMU_VAL": 80.0}]}
    monkeypatch.setattr(ib.requests, "post", lambda *a, **k: Reply(months))
    monkeypatch.setattr(ib.requests, "get", lambda u, **k: Reply({"f/sep": table}[u]))
    http = type("H", (), {"get_json": lambda self, u: old})()
    got = [(r["source_model"], r["metric"], r["value"], r["as_of"], r["url"], r["settings"]) for r in ib.adapter_openvlm(http, src)]
    assert got == [("A-1", "mmmu_val", 50.0, "2025-09-17", "old", "c1"), ("B", "mmmu_val", 60.0, "2026-09-03", "new", "c1"),
                   ("B", "ocrbench", 900.0, "2026-09-03", "new", "c2")]
    monkeypatch.setattr(ib.requests, "post", lambda *a, **k: (_ for _ in ()).throw(ib.requests.ConnectionError("down")))
    assert len(ib.adapter_openvlm(http, src)) == 1
