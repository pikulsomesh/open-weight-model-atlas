"""Cells leave out empty optional fields (pipeline/build.py), and the Croissant record copes with it."""


def test_compact_cell_drops_only_empty_optional_fields():
    import json

    from pipeline.build import CELL_REQUIRED, compact_cell
    from pipeline.common import ROOT

    empty = {"sub_area": "text.chat", "model_id": "o/m", "compute_tier": "phone_8g", "feasibility": "no",
             "best_variant_id": None, "quant_label": None, "norm_score": None, "norm_score_commercial": None,
             "speed": None, "run": None, "alternatives": [], "evidence_level": None}
    assert compact_cell(empty) == {k: empty[k] for k in CELL_REQUIRED}
    full = {**empty, "feasibility": "fits", "best_variant_id": "o/m::q4", "norm_score": 0.0,   # a zero is a value
            "speed": {"value": 0.0, "std": None}, "alternatives": ["o/m::q8"], "evidence_level": "PREDICTED"}
    slim = compact_cell(full)
    assert set(full) - set(slim) == {"quant_label", "norm_score_commercial", "run"}
    assert all(slim[k] == full[k] for k in slim)
    # reading a missing field as null (or an empty list) gives back the full cell
    assert {k: slim.get(k, [] if k == "alternatives" else None) for k in full} == full
    schema = json.loads((ROOT / "config" / "atlas.schema.json").read_text())
    assert sorted(CELL_REQUIRED) == sorted(schema["$defs"]["cell"]["required"])


def test_croissant_declares_only_fields_every_row_has():
    import sys

    from pipeline.common import ROOT
    sys.path.insert(0, str(ROOT / "tools"))
    from build_croissant import readable_fields

    fields = [("model_id", "sc:Text", ""), ("norm_score", "sc:Float", "")]
    assert readable_fields([{"model_id": "a", "norm_score": None}, {"model_id": "b", "norm_score": 1.0}], fields) == fields
    assert readable_fields([{"model_id": "a"}, {"model_id": "b", "norm_score": 1.0}], fields) == fields[:1]
