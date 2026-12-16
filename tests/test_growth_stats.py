import csv
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("growth_stats", Path(__file__).parents[1] / "tools" / "growth_stats.py")
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)


def test_merge_keeps_old_days_and_replaces_overlap(tmp_path):
    p = tmp_path / "v.csv"
    f = ["date", "count", "uniques"]
    gs.merge(p, [{"date": "2026-12-01", "count": 5, "uniques": 1}, {"date": "2026-12-02", "count": 1, "uniques": 1}], ("date",), f)
    gs.merge(p, [{"date": "2026-12-02", "count": 4, "uniques": 2}, {"date": "2026-12-03", "count": 2, "uniques": 1}], ("date",), f)
    rows = list(csv.DictReader(p.open()))
    assert [(r["date"], r["count"]) for r in rows] == [("2026-12-01", "5"), ("2026-12-02", "4"), ("2026-12-03", "2")]


def test_merge_replaces_one_collection_block(tmp_path):
    p = tmp_path / "r.csv"
    f = ["collected_on", "referrer", "count", "uniques"]
    gs.merge(p, [{"collected_on": "d1", "referrer": "a", "count": 1, "uniques": 1}], ("collected_on", "referrer"), f, {"collected_on": "d1"})
    gs.merge(p, [{"collected_on": "d1", "referrer": "b", "count": 2, "uniques": 1}], ("collected_on", "referrer"), f, {"collected_on": "d1"})
    assert [r["referrer"] for r in csv.DictReader(p.open())] == ["b"]


def test_changelog_row_parse():
    body = "| edge models | 4119 | 4132 | +13 |\n| edge models with speed MEASURED | 1849 | 1853 | +4 |"
    assert gs._row(body, "edge models") == ("4119", "4132")
    assert gs._row(body, "edge models with speed MEASURED") == ("1849", "1853")
