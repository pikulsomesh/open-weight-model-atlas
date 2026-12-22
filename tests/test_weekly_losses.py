from tools.weekly_losses import report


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
