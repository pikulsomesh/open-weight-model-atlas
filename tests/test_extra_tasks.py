import csv
import io

import pytest

from tools import extra_tasks as x

CLIP = '''
_A = dict(openai=_pcfg(url="u", hf_hub="timm/a.openai/"), local=_pcfg(url="u"))
_PRETRAINED = {"ViT-A": _A, "SigLIP": dict(webli=_slpcfg(hf_hub='timm/SigLIP/'))}
'''


def test_repo_from_link_only_accepts_model_pages():
    assert x.repo_from_link("https://huggingface.co/org/m-1.5/tree/main/x") == "org/m-1.5"
    for bad in ("https://huggingface.co/spaces/org/m", "https://arxiv.org/abs/1", None, ""):
        assert x.repo_from_link(bad) is None


def test_relative_error_is_a_geometric_mean_over_every_test():
    assert x.relative_error({"a": 1.0, "b": 2.0}, {"a": 2.0, "b": 1.0}) == pytest.approx(1.0)
    assert x.relative_error({"a": 1.0}, {"a": 2.0, "b": 1.0}) is None      # one test missing: no score
    assert x.relative_error({"a": 1.0}, {}) is None


def test_gift_scores_leave_out_leaks_agents_and_fixed_links():
    def entry(model, kind="zero-shot", leak=False, link="https://huggingface.co/o/{}", v=1.0):
        return {"model": model, "type": kind, "saw_test_data": leak, "link": link.format(model), "values": {"d": v}}
    raw = {"entries": {"Seasonal_Naive": entry("sn", "statistical", v=2.0), "a": entry("a"), "b": entry("b", leak=True),
                       "c": entry("c", "agentic"), "d": entry("d"), "e": entry("e"), "f": entry("f", "fine-tuned")}}
    assert x.gift_scores(raw, {"d": None, "e": "o/right"}) == {"o/a": 0.5, "o/right": 0.5}


def test_openclip_repos_reads_both_styles_without_running_the_file():
    m = x.openclip_repos(CLIP)
    assert m[("ViT-A", "openai")] == m[("ViT-A-quickgelu", "openai")] == "timm/a.openai"
    assert m[("SigLIP", "webli")] == "timm/SigLIP" and ("ViT-A", "local") not in m


def test_memory_only_offers_compression_where_the_task_allows_it():
    assert x.memory(1e9, 4e9, True, 12)["fits_16gb"] == "yes"
    assert x.memory(8e9, 16e9, True, 12)["fits_16gb"] == "compressed"
    assert x.memory(8e9, 16e9, False, 12)["fits_16gb"] == "no"
    assert x.memory(8e9, None, True, 12)["fits_16gb"] is None


class Lic:
    def classify(self, family, tag, mid):
        return {"license_tier": "A" if tag == "mit" else "E", "license_id": tag, "license_treatment_note": None}


def world(n_scored, n_listed):
    ids = [f"o/m{i}" for i in range(n_listed)]
    meta = {"license": "mit", "gated": "false", "downloads": 900, "likes": 9, "created_at": "2026-01-01", "params_total": 1e8,
            "weights_bytes_files": 4e8, "accessed": "2026-12-22"}
    cfg = {"bar": {"min_open_models": 10, "min_scored": 5, "min_downloads": 500, "min_likes": 5},
           "tasks": [{"id": "t", "name": "T", "plain": "p", "hub": [], "tables": [
               {"id": "tb", "title": "TB", "unit": "error", "higher_is_better": False, "digits": 1, "explain": "", "run_by": "",
                "url": "u", "as_of": "2026-01", "scores": {m: 10 - i for i, m in enumerate(ids[:n_scored])}}]}]}
    hub = {"updated": "2026-12-22", "lists": {"t": {"models": dict.fromkeys(ids)}}, "models": {m: dict(meta) for m in ids}}
    atlas = {"generated_at": "g", "records": [{"model_id": "o/m0", "variant_repo_id": "o/m0", "license_tier": "D", "license_id": "nc"}]}
    return cfg, hub, atlas, {"fit_fallback": {"by_class": {"cpu": {"reserve_gb": 4.0}}}}


def test_build_applies_the_bar_sorts_and_reuses_the_atlas_license():
    cfg, hub, atlas, pipe = world(6, 12)
    hub["models"]["o/m5"]["downloads"] = 10      # below the bar: its score is not shown
    out = x.build(cfg, {}, hub, atlas, pipe, Lic())
    t = out["tasks"][0]
    assert t["counts"] == {"open_models": 12, "scored": 5, "scored_not_in_atlas": 4}
    assert [r["model_id"] for r in t["tables"][0]["rows"]] == ["o/m4", "o/m3", "o/m2", "o/m1", "o/m0"]
    assert out["models"]["o/m0"]["license"] == "D" and out["models"]["o/m1"]["license"] == "A"


@pytest.mark.parametrize("scored,listed", [(4, 12), (6, 9)])
def test_build_leaves_out_tasks_below_the_bar(scored, listed):
    cfg, hub, atlas, pipe = world(scored, listed)
    out = x.build(cfg, {}, hub, atlas, pipe, Lic())
    assert out["tasks"] == [] and out["left_out"] == [{"id": "t", "open_models": listed, "scored": scored}]


def test_curated_tables_cite_a_source_and_a_date():
    for t in x.load_config("extra_tasks.yaml")["tasks"]:
        assert t["tables"], t["id"]
        for tb in t["tables"]:
            assert tb["url"].startswith("https://") and tb["run_by"] and tb["explain"]
            assert "loader" in tb or (tb["where"] and tb["as_of"] and len(tb["scores"]) >= 3)


def test_gift_values_reads_the_leaderboard_file():
    body = io.StringIO()
    w = csv.writer(body); w.writerow(["dataset", x.GIFT_METRIC]); w.writerow(["d", "0.5"])
    assert x.gift_values(body.getvalue()) == {"d": 0.5}
