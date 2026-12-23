from tools.weekly_losses import holds, report


def rec(mid, score=None):
    return {"model_id": mid, "variant_repo_id": mid, "quant_method": "none", "role": "edge", "is_variant": False,
            "norm_score": {"text.chat": {"value": score, "evidence_level": "PUBLISHED"}} if score else {}}


def test_lists_lost_models_and_lost_scores_apart():
    old = {"records": [rec("a/gone", 0.5), rec("a/kept", 0.6), rec("a/unscored", 0.7)], "references": []}
    new = {"records": [rec("a/kept", 0.6), rec("a/unscored"), rec("a/new", 0.9)], "references": []}
    md, models, scores = report(old, new, {"a/gone": "deleted on the Hub"})
    assert (models, scores) == (1, 1)
    assert "- `a/gone`: deleted on the Hub" in md
    assert "| text.chat | 1 | `a/unscored` |" in md


def test_long_lists_are_cut_but_counted():
    old = {"records": [rec(f"a/m{i:02d}", 0.5) for i in range(25)], "references": []}
    new = {"records": [rec(f"a/m{i:02d}") for i in range(25)], "references": []}
    md, models, scores = report(old, new, {})
    assert (models, scores) == (0, 25)
    assert "| 25 |" in md and "and 5 more" in md


def test_nothing_lost():
    atlas = {"records": [rec("a/kept", 0.6)], "references": []}
    assert report(atlas, atlas, {})[1:] == (0, 0)


def test_reason_for_a_model_the_hub_moved():
    from pipeline.ingest_hf import moved_reason
    assert moved_reason("a/old", {"model_id": "a/new"}) == "renamed on the Hub to a/new"
    assert "deleted" in moved_reason("a/old", None)
    assert moved_reason("a/same", {"model_id": "a/same"}) is None


def test_weekly_check():
    def atlas(*recs):
        return {"records": list(recs), "references": []}

    day = "2027-01-02"
    old = atlas(*(rec(f"a/m{i:02d}", 0.5) for i in range(40)))
    keep = [rec(f"a/m{i:02d}", 0.5) for i in range(1, 40)]
    assert holds(old, old, {}, day) == []
    assert "always reviewed" in holds(old, old, {}, "2026-12-25")[0]
    assert "without a confirmed reason" in holds(old, atlas(*keep), {}, day)[0]
    deleted = {f"a/m{i:02d}": "deleted or made private on the Hub" for i in range(40)}
    assert holds(old, atlas(*keep), deleted, day) == []
    assert "26 models are gone from the Hub" in holds(old, atlas(*keep[25:]), deleted, day)[0]
    moved = {"a/m00": "renamed on the Hub to b/new"}
    assert holds(old, atlas(*keep, rec("b/new", 0.5)), moved, day) == []
    assert "without a confirmed reason" in holds(old, atlas(*keep), moved, day)[0]   # the new name is not there
    lose = lambda n: atlas(*(rec(f"a/m{i:02d}", None if i < n else 0.5) for i in range(40)))  # noqa: E731
    assert holds(old, lose(4), {}, day) == []
    assert holds(old, lose(5), {}, day) == ["text.chat loses 5 of 40 scores"]
