"""A model's size counts everything it needs to run (the author, 2026-12-22). No network."""
import pytest

from pipeline import whole_size as W


def total(parts):
    return round(sum(parts.values()) / 1e9, 1)


def test_text_encoder_counts():
    # Kandinsky 6.0 Lite: the Hub counts the denoiser alone
    parts = W.component_params({"transformer": 6.36e9, "text_encoder": 16.6e9, "vae": 0.98e9}, 3.18e9)
    assert total(parts) == 12.0
    assert "text encoder 8.3B" in W.parts_text(parts)


def test_shared_encoders_are_known_in_both_precisions():
    fp32 = W.component_params({"transformer": 2.838e9, "text_encoder": 22.724e9, "vae": 0.5076e9}, 1.419e9)
    fp16 = W.component_params({"transformer": 2.838e9, "text_encoder": 11.362e9, "vae": 0.2538e9}, 1.419e9)
    assert total(fp32) == total(fp16) == 7.2


def test_fp32_files_are_not_counted_twice():
    # Juggernaut XL v8 was listed at 6.9B because its FP32 bytes were read as FP16
    parts = W.component_params({"unet": 10.27e9, "text_encoder": 0.4924e9, "text_encoder_2": 2.7788e9, "vae": 0.3348e9}, None)
    assert total(parts) == 3.5


def test_hub_count_beats_a_lookalike():
    # the 5.08B denoiser of MOSS-Image has the bytes of an FP32 SDXL UNet
    assert W.component_params({"transformer": 10.16e9, "vae": 0.25e9}, 5.08e9)["transformer"] == pytest.approx(5.08e9)


def test_second_copies_and_filters_do_not_count_but_a_second_denoiser_does():
    parts = W.component_params({"transformer": 28.58e9, "transformer_2": 28.58e9, "transformer_init": 28.58e9,
                                "safety_checker": 1.2e9, "text_encoder": 11.362e9}, 14.29e9)
    assert set(parts) == {"transformer", "transformer_2", "text_encoder"}


def test_no_main_network_means_no_total():
    assert W.component_params({"text_encoder": 19.05e9, "vae": 0.33e9}, None) == {}
    assert W.component_params(None, 1e9) == {}


def test_staged_loading_takes_the_larger_step():
    klein = W.staged_peak_gb([(8.05, 4.02e9)], (7.92, 3.96e9), 0.5, 1.5)
    assert klein == pytest.approx(9.42)
    # FP32 weights above the budget run in BF16
    assert W.staged_peak_gb([(19.05, 4.762e9)], (5.1, 2.55e9), 0.5, 1.5) == pytest.approx(10.02, abs=0.01)


def test_curated_sizes_are_complete():
    rows = W.curated_sizes()
    assert len(rows) > 100
    for m, r in rows.items():
        assert r["source"].startswith("https://"), m
        assert r["status"] in ("counted", "complete", "unconfirmed"), m
        assert bool(r["params_total"]) == (r["status"] == "counted") == bool(r["parts"]), m


def test_new_model_without_a_known_size_is_reported():
    from tools.check_snapshot_rules import check
    rec = {"id": "new/video-model::bf16", "model_id": "new/video-model", "variant_repo_id": "new/video-model",
           "quant_method": "none", "params_total": 1e9, "role": "edge", "sub_area": "video.t2v", "area": "video",
           "is_variant": False, "license_tier": "A", "notes": None}
    assert check({"records": [rec], "cells": [], "references": []})["R19_parts_not_counted"] == ["video.t2v new/video-model"]
    done = {**rec, "notes": W.NOTE + ": denoiser 1.0B."}
    assert check({"records": [done], "cells": [], "references": []})["R19_parts_not_counted"] == []
