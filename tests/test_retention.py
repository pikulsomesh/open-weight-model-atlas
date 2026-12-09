import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "retention"))

import merge  # noqa: E402
import plan  # noqa: E402
import run_task  # noqa: E402


def test_cumulative_to_vector():
    assert run_task.cumulative_to_vector([(1, 100.0), (2, 50.0), (3, 66.66666667), (4, 75.0)]) == [1, 0, 1, 1]


def test_parse_winogrande_and_mc():
    wg = "1\t100.0000\t -1.234567   -2.345678  1  1\n2\t50.0000\t-12.345678   -2.345678  2  1\n" \
         "Final Winogrande score(2 tasks): 50.0000 +/- 35.3553\n"
    assert run_task.parse_eval("winogrande", wg)["correct_vector"] == "10"
    mc = "\ntask\tacc_norm\n1\t0.00000000\n2\t50.00000000\n\nFinal result: 50.0000 +/- 35.3553\n"
    r = run_task.parse_eval("arc_challenge", mc)
    assert r["acc"] == 0.5 and r["correct_vector"] == "01"


def test_pick_files_matches_speed_rule():
    files = {"Qwen3-0.6B-Q4_K_M.gguf": 1, "Qwen3-0.6B-UD-Q4_K_M.gguf": 1, "sub/Qwen3-0.6B-Q4_K_M.gguf": 1,
             "Big-Q8_0-00001-of-00002.gguf": 1, "Qwen3-0.6B-BF16.gguf": 2}
    got = plan.pick_files(files, ["Q4_K_M", "Q8_0", "BF16"])
    assert got["Q4_K_M"]["file"] == "Qwen3-0.6B-Q4_K_M.gguf"
    assert "Q8_0" not in got and got["BF16"]["file"] == "Qwen3-0.6B-BF16.gguf"


def test_chance_adjusted():
    assert merge.adj(0.25, 0.5, 0.25) == 0
    assert merge.adj(0.5, 0.5, 0.25) == 100


def test_choose_reference_order(monkeypatch):
    cfg = {"reference_quants": ["BF16", "F16"], "reference_fallback": ["Q8_0"]}
    gb = 1e9
    # own BF16 that fits wins
    q, info, rr = plan.choose_reference({}, cfg, {"BF16": {"file": "a-BF16.gguf", "bytes": 3 * gb}}, 9.5)
    assert (q, rr) == ("BF16", None)
    # no own reference: another publisher's F16
    monkeypatch.setattr(plan, "list_repo", lambda repo: {"m-f16.gguf": 6 * gb} if repo == "other/m" else {})
    q, info, rr = plan.choose_reference({"ref_repos": ["missing/m", "other/m"]}, cfg,
                                        {"Q8_0": {"file": "m-Q8_0.gguf", "bytes": 4 * gb}}, 9.5)
    assert (q, info["file"], rr) == ("F16", "m-f16.gguf", "other/m")
    # 8B: BF16 too big for the runner disk -> Q8_0 fallback
    q, info, rr = plan.choose_reference({}, cfg, {"BF16": {"file": "b.gguf", "bytes": 16 * gb},
                                                  "Q8_0": {"file": "q8.gguf", "bytes": 8.7 * gb}}, 9.5)
    assert (q, rr) == ("Q8_0", None)
