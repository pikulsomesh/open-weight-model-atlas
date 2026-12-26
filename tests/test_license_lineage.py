"""Which license governs a model built from other models (pipeline/license_lineage.py). No network."""
from pathlib import Path

import yaml

from pipeline.classify import Licenser, family_of
from pipeline.license_lineage import TIER_RANK, Lineage

ROOT = Path(__file__).resolve().parents[1]
RULES = yaml.safe_load((ROOT / "config/license_rules.yaml").read_text())
TEXTS = yaml.safe_load((ROOT / "curated/license_audit.yaml").read_text())["licenses"]
REVIEWED = yaml.safe_load((ROOT / "curated/license_lineage.yaml").read_text())["models"]


def lineage(catalog, reviewed=()):
    rows = {m: {"family": family_of(m), "tag": None, "name": None, "bases": [], **c} for m, c in catalog.items()}
    return Lineage(Licenser(), family_of, rows, list(reviewed))


def test_tag_rules_match_the_audited_text():
    linked = [r for r in RULES["rules"] if r.get("audited_license")]
    assert linked
    for r in linked:
        assert TEXTS[r["audited_license"]]["tier"] == r["tier"], r["id"]
    for lid in RULES.get("license_names") or {}:
        assert lid in TEXTS, lid


def test_parent_two_steps_up_decides():
    x = lineage({"me/tune": {"tag": "apache-2.0", "bases": ["you/tune"]},
                 "you/tune": {"tag": "mit", "bases": ["Qwen/Qwen2.5-3B-Instruct"]}})
    got = x.resolve("me/tune")
    assert (got["license_tier"], got["license_from"]) == ("D", "Qwen/Qwen2.5-3B-Instruct")
    assert "through you/tune" in got["license_treatment_note"] and "Apache-2.0" in got["license_treatment_note"]
    assert got["license_use_cases"]["saas"] == "prohibited"


def test_strictest_of_several_parents():
    x = lineage({"me/merge": {"tag": "apache-2.0", "bases": ["a/a", "b/b", "c/c"]},
                 "a/a": {"tag": "gemma"}, "b/b": {"tag": "cc-by-nc-4.0"}, "c/c": {"tag": "mit"}})
    assert x.resolve("me/merge")["license_from"] == "b/b"


def test_parent_in_the_same_tier_adds_its_conditions():
    x = lineage({"me/a": {"tag": "gemma", "bases": ["meta-llama/Llama-3.2-1B"]}, "meta-llama/Llama-3.2-1B": {"tag": "llama3.2"}})
    got, own, up = x.resolve("me/a"), x.own("me/a"), x.resolve("meta-llama/Llama-3.2-1B")
    assert (got["license_tier"], got["license_id"]) == ("B", own["license_id"]) and "license_from" not in got
    assert set(got["license_conditions"]) == set(own["license_conditions"]) | set(up["license_conditions"])
    assert "follow both" in got["license_treatment_note"]


def test_unknown_licenses_change_nothing():
    x = lineage({"me/a": {"tag": "mit", "bases": ["no/license"]}, "no/license": {},
                 "me/none": {"bases": ["b/b"]}, "b/b": {"tag": "cc-by-nc-4.0"}})
    assert x.resolve("me/a")["license_tier"] == "A" and "license_from" not in x.resolve("me/a")
    assert x.resolve("me/none")["license_tier"] == "E"


def test_stricter_child_keeps_its_own_license_and_cycles_end():
    x = lineage({"me/nc": {"tag": "cc-by-nc-4.0", "bases": ["a/a"]}, "a/a": {"tag": "gemma", "bases": ["me/nc"]}})
    assert "license_from" not in x.resolve("me/nc")
    assert x.resolve("a/a")["license_tier"] == "D"


def test_reviewed_parent_and_not_parent():
    cat = {"me/vlm": {"tag": "apache-2.0", "bases": ["wrong/nc"]}, "wrong/nc": {"tag": "cc-by-nc-4.0"}}
    assert lineage(cat, [{"model_id": "me/vlm", "not_parents": ["wrong/nc"]}]).resolve("me/vlm")["license_tier"] == "A"
    got = lineage(cat, [{"model_id": "me/vlm", "not_parents": ["wrong/nc"], "parents": [{"id": "google/gemma-2-2b"}]}])
    assert got.resolve("me/vlm")["license_id"] == "LicenseRef-gemma"


def test_card_that_limits_use():
    cat = {"me/a": {"tag": "mit"}, "me/nc": {"tag": "cc-by-nc-4.0"}}
    say = {"quote": "**For research purposes only.**", "source_url": "https://x", "checked": "2026-12-22"}
    x = lineage(cat, [{"model_id": m, "card_limit": "research", **say} for m in cat])
    a = x.resolve("me/a")
    assert a["license_tier"] == "B" and set(a["license_use_cases"].values()) == {"conditional"}
    assert '"For research purposes only."' in a["license_treatment_note"]
    assert x.resolve("me/nc")["license_tier"] == "D"
    data = lineage(cat, [{"model_id": "me/a", "card_limit": "data", **say}]).resolve("me/a")
    assert data["license_tier"] == "A" and data["license_treatment_note"]


def test_license_file_counts_only_without_a_known_tag():
    files = {m: {"license": "LicenseRef-exaone-1.2-nc", "file": "LICENSE"} for m in ("me/none", "me/other", "me/mit")}
    x = Lineage(Licenser(), family_of, {"me/none": {"tag": None}, "me/other": {"tag": "other"}, "me/mit": {"tag": "mit"}},
                files=files)
    assert [x.resolve(m)["license_tier"] for m in files] == ["D", "D", "A"]


def test_license_file_map_is_current():
    import subprocess
    import sys
    r = subprocess.run([sys.executable, str(ROOT / "tools/build_license_files.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_permissive_file_needs_the_cards_agreement():
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    from build_license_files import card_agrees
    assert card_agrees("mit", None) and card_agrees("mit", ["This model is released under the MIT License."])
    # DeepSeek-Prover-V2: its LICENSE file is MIT, for the code only
    assert not card_agrees("mit", ["The use of these models is subject to [the Model License](LICENSE-MODEL)."])
    assert not card_agrees("mit", ["MIT for the code, the Model License for the weights."])
    assert not card_agrees("mit", ["We submit the weights under a research license."])


def test_reviewed_file_is_complete():
    seen = set()
    for x in REVIEWED:
        assert x["model_id"] not in seen, x["model_id"]
        seen.add(x["model_id"])
        assert x.get("quote") and x["source_url"].startswith("https://") and x["checked"], x["model_id"]
        assert x.get("license") or x.get("parents") or x.get("not_parents") or x.get("card_limit") in ("research", "data"), x["model_id"]
        assert not x.get("license") or x["license"] in TEXTS, x["license"]


def test_reviewed_models_end_no_looser_than_their_parents():
    x = lineage({}, REVIEWED)
    for r in REVIEWED:
        got = x.resolve(r["model_id"])["license_tier"]
        for p in r.get("parents") or []:
            want = TEXTS[p["license"]]["tier"] if p.get("license") else x.resolve(p["id"])["license_tier"]
            if "E" not in (got, want):
                assert TIER_RANK[got] >= TIER_RANK[want], r["model_id"]
