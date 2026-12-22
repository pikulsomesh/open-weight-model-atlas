"""Unit tests for the quality harness's metric code (no models, no downloads)."""
import json
import math

from quality.common import Result, bootstrap_ci, mean_ci, seeded_sample
from quality.merge import main as merge_main
from quality.plan import build, parse_commit_filters
from quality.run_rerank import ndcg_at_10, suite_ci, suite_value
from quality.textnorm import corpus_wer, word_errors


def test_word_errors_basic():
    assert word_errors("the cat sat", "the cat sat") == (0, 3)
    assert word_errors("the cat sat", "the bat sat on") == (2, 3)
    assert word_errors("hello world", "") == (2, 2)
    assert corpus_wer([(1, 4), (1, 6)]) == 0.2


def test_ndcg():
    q = {"a": 1, "b": 2}
    assert math.isclose(ndcg_at_10(["b", "a", "x"], q), 1.0)
    assert ndcg_at_10(["x", "y"], q) == 0.0
    worse = ndcg_at_10(["a", "b"], q)
    assert 0 < worse < 1
    # relevant doc outside the candidates still counts in the ideal DCG
    assert ndcg_at_10(["b"], q) < 1.0


def test_suite_and_ci():
    per = {"s": [1.0, 0.0, 1.0, 1.0], "n": [0.5, 0.5]}
    assert math.isclose(suite_value(per), (0.75 + 0.5) / 2)
    lo, hi = suite_ci(per, n_boot=200)
    assert lo <= suite_value(per) <= hi


def test_bootstrap_and_sample():
    m, ci = mean_ci([1, 2, 3, 4, 5])
    assert m == 3 and ci[0] < 3 < ci[1]
    assert bootstrap_ci(1, lambda i: 0) == []
    a = seeded_sample([str(i) for i in range(100)], 10)
    b = seeded_sample([str(i) for i in reversed(range(100))], 10)
    assert a == b and len(a) == 10


def test_plan_filters():
    assert parse_commit_filters("x [quality tasks=asr limit=5] y") == {"tasks": "asr", "limit": "5"}
    cfg = {"defaults": {"timeout_minutes": {"tts": 10, "asr": 10}}, "handlers": {"h": {"pip": ["p"]}, "human": {}},
           "task_pip": {"tts": ["t"]},
           "tts": [{"id": "m1", "model_id": "o/m1", "handler": "h", "record_id": "o/m1::f32"}],
           "asr": [{"id": "w", "model_id": "o/w", "handler": "h", "record_id": "o/w::f32", "int8_record_id": "o/w::i8"}]}
    out = build(cfg, ["tts", "asr"], "all", 0)
    ids = [j["id"] for j in out["eval"]]
    assert ids == ["_human", "m1", "w"]
    w = out["eval"][-1]
    assert w["variants"] == "original,int8dyn" and w["record_ids"] == "o/w::f32,o/w::i8"
    assert out["prep"] == ["asr", "tts"]
    assert [j["id"] for j in build(cfg, ["asr"], "w", 0)["eval"]] == ["w"]


def test_result_and_merge(tmp_path, monkeypatch):
    r = Result(tmp_path / "parts" / "a.json", "asr", "o/w")
    r.add(model_id="o/w", metric="librispeech_clean_wer", value=0.05, unit="fraction", higher_is_better=False,
          settings="librispeech_test_clean;n=500;seed=0;greedy;whisper_en_norm;fp32", n=500, ci95=[0.04, 0.06],
          record_id="o/w::f32", precision="fp32", items=[{"id": "u1", "errors": 1, "words": 20}])
    try:
        raise ValueError("boom")
    except ValueError as e:
        r.error("o/w:int8dyn", e)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["merge", "parts", "--out-dir", "outq", "--run-id", "7"])
    merge_main()
    csvs = list((tmp_path / "outq").glob("asr_*_run7.csv"))
    assert len(csvs) == 1
    text = csvs[0].read_text()
    assert text.splitlines()[0].startswith("source,source_model,match_hint,metric,value")
    assert "atlas_measured" in text and "MEASURED" in text
    assert "boom" in (tmp_path / "summary.md").read_text()
    # smoke runs never write rows
    monkeypatch.setattr("sys.argv", ["merge", "parts", "--out-dir", "outs", "--run-id", "8", "--smoke"])
    merge_main()
    assert not (tmp_path / "outs").exists()
    ex = json.loads(json.loads((tmp_path / "parts" / "a.json").read_text())["rows"][0]["extra"])
    assert ex["record_id"] == "o/w::f32" and ex["n"] == 500


def test_item_shards_plan_and_join(tmp_path, monkeypatch):
    """A slow model split into item shards gives exactly the rows (value, 95% CI) of one job."""
    import random

    from quality.common import Result
    from quality.run_tts import item_shard, tts_row_args

    cfg = {"defaults": {"timeout_minutes": {"tts": 10}}, "handlers": {"h": {}, "human": {}},
           "tts": [{"id": "slow", "model_id": "o/slow", "handler": "h", "record_id": "", "item_shards": 3}]}
    jobs = build(cfg, ["tts"], "slow", 0)["eval"]
    assert [j["item_shard"] for j in jobs] == ["", "1/3", "2/3", "3/3"]  # _human anchor + 3 shards
    assert [j["id"] for j in build(cfg, ["tts"], "slow", 8)["eval"]] == ["_human", "slow"]  # smoke stays one job
    assert item_shard("") == (1, 1) and item_shard("2/3") == (2, 3)

    rng = random.Random(1)
    per = [{"id": f"u{i}", "idx": i, "errors": rng.randrange(4), "words": 10 + rng.randrange(5),
            "hyp": "", "utmos": 3 + rng.random(), "dur_s": 2.0} for i in range(20)]
    common = {"settings_wer": "w;fp32", "settings_mos": "m;fp32", "precision": "fp32"}
    whole = tts_row_args(model_id="o/slow", record_id="o/slow::original", per_item=per, extra={}, **common)
    for k in (1, 2, 3):
        r = Result(tmp_path / "parts" / f"s{k}.json", "tts", "o/slow")
        r.partial(model_id="o/slow", record_id="o/slow::original", shard=k, n_shards=3, n_total=20,
                  per_item=[x for x in per if x["idx"] % 3 == k - 1], extra={"failed_sentences": 0, "synth_wall_s": 5},
                  machine_id="m", run_url="u", measured_by="project", **common)
        if k == 2:  # an incomplete set must not produce rows
            monkeypatch.chdir(tmp_path)
            monkeypatch.setattr("sys.argv", ["merge", "parts", "--out-dir", "o2", "--run-id", "1"])
            merge_main()
            assert not (tmp_path / "o2").exists() and "incomplete" in (tmp_path / "summary.md").read_text()
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("sys.argv", ["merge", "parts", "--out-dir", "o3", "--run-id", "2"])
    merge_main()
    import csv

    rows = list(csv.DictReader(open(next((tmp_path / "o3").glob("tts_*_run2.csv")))))
    got = {r["metric"]: (float(r["value"]), json.loads(r["extra"])) for r in rows}
    for w in whole:
        v, ex = got[w["metric"]]
        assert math.isclose(v, round(w["value"], 6))
        assert ex["ci95"] == [round(c, 6) for c in w["ci95"]] and ex["n"] == 20 and ex["item_shards"] == 3
        assert ex["synth_wall_s"] == 15


def test_clone_rows_and_plan():
    """Voice-cloning task: the human anchor job is planned, rows carry clone_wer and speaker_sim."""
    from quality.run_tts import clone_row_args

    cfg = {"defaults": {"timeout_minutes": {"clone": 10}}, "handlers": {"h": {}, "human": {}},
           "clone": [{"id": "c", "model_id": "o/c", "handler": "h", "record_id": ""}]}
    assert [j["id"] for j in build(cfg, ["clone"], "c", 0)["eval"]] == ["_human", "c"]
    per = [{"id": f"u{i}", "idx": i, "errors": i % 2, "words": 10, "hyp": "", "sim": 0.5 + i / 100, "dur_s": 2.0}
           for i in range(10)]
    rows = clone_row_args(model_id="o/c", record_id="o/c::original", per_item=per, settings_wer="w",
                          settings_mos="s", precision="fp32", extra={})
    got = {r["metric"]: r for r in rows}
    assert set(got) == {"clone_wer", "speaker_sim"}
    assert math.isclose(got["clone_wer"]["value"], 0.05) and not got["clone_wer"]["higher_is_better"]
    assert math.isclose(got["speaker_sim"]["value"], 0.545) and got["speaker_sim"]["settings"] == "s"


def test_stat_shards_match_one_job(tmp_path, monkeypatch):
    """Rerank, ASR and image shards join into the value, CI and items of one unsharded job."""
    import csv
    import random

    from quality.shards import finish

    rng = random.Random(2)
    cases = {
        "rerank": ("suite_ndcg", "rerank_ndcg10", [{"id": str(i), "idx": i, "ds": "a" if i < 9 else "b", "ndcg10": rng.random()} for i in range(20)]),
        "asr": ("corpus_wer", "librispeech_clean_wer", [{"id": str(i), "idx": i, "errors": rng.randrange(3), "words": 9} for i in range(20)]),
        "t2i": ("mean:clipscore", "clipscore_parti", [{"id": str(i), "idx": i, "clipscore": 20 + rng.random()} for i in range(20)]),
    }
    monkeypatch.chdir(tmp_path)
    for task, (agg, metric, items) in cases.items():
        row = dict(model_id="o/big", metric=metric, unit="u", higher_is_better=True, settings="s;gguf-q8_0",
                   record_id="o/big::gguf-q8_0", precision="gguf-q8_0", extra={"weights_quant": "gguf-q8_0", "gen_wall_s": 2.0})
        whole = Result(tmp_path / "whole.json", task, "o/big")
        finish(whole, agg=agg, per_item=items, n_total=20, shard=(1, 1), row=row)
        for k in (1, 2, 3):
            r = Result(tmp_path / task / f"s{k}.json", task, "o/big")
            finish(r, agg=agg, per_item=items[k - 1::3], n_total=20, shard=(k, 3), row=row)
            assert not r.data["rows"]
            monkeypatch.setattr("sys.argv", ["merge", task, "--out-dir", f"{task}-{k}", "--run-id", "1"])
            merge_main()
            assert bool(list((tmp_path / f"{task}-{k}").glob("*.csv"))) == (k == 3)
        got = list(csv.DictReader(open(next((tmp_path / f"{task}-3").glob("*.csv")))))
        want, ex = whole.data["rows"][0], json.loads(got[0]["extra"])
        assert len(got) == 1 and math.isclose(float(got[0]["value"]), want["value"])
        assert ex["ci95"] == json.loads(want["extra"])["ci95"] and ex["n"] == 20 and ex["gen_wall_s"] == 6.0


def test_larger_models_plan_and_sd_command():
    import yaml

    from quality.gguf import sd_command
    from quality.plan import HERE

    cfg = yaml.safe_load((HERE / "models.yaml").read_text())
    jobs = build(cfg, ["asr", "rerank", "t2i", "edit"], "qwen3-reranker-8b-q8,qwen-image-edit-2511-q3,flux1-schnell-q5", 0)["eval"]
    names = [j["id"] for j in jobs]
    assert names.count("_copy_source") == 1 and sum(n.startswith("qwen3-reranker-8b-q8-s") for n in names) == 10
    for t in ("asr", "rerank", "t2i", "edit"):  # every quantized-file row names its precision and never the original record
        for m in cfg[t]:
            if m["handler"].startswith("gguf_") or m["handler"] == "sdcpp":
                assert "::gguf-" in m["record_id"] and m["opts"]["precision"].startswith("gguf-")
    files = {"diffusion-model": {"path": "/m/d.gguf"}, "lora": {"path": "/m/l4.safetensors"}}
    cmd = sd_command("sd", files, {"steps": 4, "guidance": 1.0, "args": ["--mmap"]}, prompt="a cat", seed=3, size=512,
                     out="o.png", ref="r.png")
    assert cmd[:3] == ["sd", "--diffusion-model", "/m/d.gguf"] and "a cat<lora:l4:1>" in cmd and cmd[-1] == "--mmap"


def test_speed_rows_that_never_feed_the_atlas(tmp_path, monkeypatch):
    from pipeline import estimate_speed as es

    (tmp_path / "bench").mkdir()
    (tmp_path / "bench" / "half_precision_runs.csv").write_text("run_id,model_id\n1,o/half\n")
    (tmp_path / "r.csv").write_text("run_id,model_id,backend,quant\n1,o/half,pytorch_cpu (x),FP32\n"
                                    "1,o/half,pytorch_cpu (x),INT8-DYNAMIC\n2,o/half,pytorch_cpu (x),FP32\n"
                                    "2,o/half,pytorch_cpu (x),AS-STORED\n1,o/half,llama_cpp_cpu,Q4_K_M\n")
    monkeypatch.setattr(es, "ROOT", tmp_path)
    assert [(r["run_id"], r["quant"]) for r in es.load_rows(["r.csv"])] == [
        ("1", "INT8-DYNAMIC"), ("2", "FP32"), ("1", "Q4_K_M")]
