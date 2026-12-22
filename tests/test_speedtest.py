"""Speed test for people's own computers: the report, its checks, storage, and the site table."""
import copy
import datetime as dt
import json
import stat
import sys
import urllib.parse
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from speedtest import atlas_speedtest as st  # noqa: E402
from speedtest import check_report as cr  # noqa: E402
from speedtest import handle_issue, reports  # noqa: E402

TODAY = dt.date(2026, 12, 22)


def report(**machine):
    def res(model, pp, tg, **kw):
        return {"model": model, "quant": "Q4_K_M", "device": "gpu", "backend": "llama_cpp_metal", "threads": 4,
                "context_before": 0, "tok_s": {"pp512": [pp, pp + 2, pp + 1], "tg128": [tg, tg + 0.4, tg + 0.2]},
                "peak_mem_gb": 0.9, "buffers_mib": {"model": 372.7, "kv": 56.0, "compute": 298.5}, **kw}
    return {"schema": st.SCHEMA, "test_version": "1.0", "mode": "standard", "date": "2026-12-21",
            "machine": {"os": "macOS 15.1", "arch": "arm64", "cpu": "Apple M2", "cores_physical": 8, "cores_logical": 8,
                        "ram_gb": 16.0, "ram_free_gb": 9.1, "swap_in_use": False, "gpu": "Apple M2 GPU", "gpu_cores": 10,
                        "vram_gb": None, "unified_memory": True, "power": "mains", **machine},
            "engine": {"llama_cpp_build": 13000, "commit": "abcdef012", "own_build": False},
            "settings": {"n_batch": 2048, "n_ubatch": 512, "type_k": "f16", "type_v": "f16", "flash_attn": False, "mmap": True},
            "results": [res("qwen3-0.6b", 1900.0, 120.0), res("qwen3-4b", 280.0, 27.0)]}


def body(r):
    return "### Speed report\n\n```json\n" + json.dumps(r) + "\n```\n\n### Before you send\n\n- [X] I ran this test"


def verdict(r, others=(), **kw):
    return cr.check(body(r), list(others), TODAY, **kw)


def test_a_normal_report_is_accepted():
    assert verdict(report())[:2] == ("accept", [])


@pytest.mark.parametrize("change", [
    lambda r: r.update(name="Jo"),
    lambda r: r["machine"].update(hostname="jos-mac"),
    lambda r: r["machine"].pop("vram_gb"),
    lambda r: r["machine"].update(cpu="<img src=x onerror=alert(1)>"),
    lambda r: r["machine"].update(cpu="@someone look"),
    lambda r: r["machine"].update(cpu="+cmd(1)"),
    lambda r: r["machine"].update(cpu="Apple M2\n@someone"),
    lambda r: r["machine"].update(os="macOS 15 $(id) `id`"),
    lambda r: r["machine"].update(ram_gb=10 ** 400),
    lambda r: r["machine"].update(ram_gb=True),
    lambda r: r.update(date="2020-01-01"),
    lambda r: r.update(mode=["full"]),
    lambda r: r.update(results=[]),
    lambda r: r["results"].append(copy.deepcopy(r["results"][0])),
    lambda r: r["results"][0].update(model="other"),
    lambda r: r["results"][0].update(backend="llama_cpp_cpu"),
    lambda r: r["results"][0]["tok_s"].update(tg128=[100.0]),
    lambda r: r["results"][0]["tok_s"].update(tg128=[float("nan"), 1.0, 2.0]),
    lambda r: r["results"][0]["tok_s"].update(tg128=[-1.0, 1.0, 2.0]),
    lambda r: r["results"][0].update(tok_s=None),
])
def test_what_the_test_cannot_write_is_rejected_without_echo(change):
    r = report()
    change(r)
    v, reasons, kept = verdict(r)
    assert v == "reject" and kept is None and reasons
    said = handle_issue.comment(v, reasons)
    assert not any(x in said for x in ("Jo", "jos-mac", "<img", "@someone"))


@pytest.mark.parametrize("text", ["", "hello", "atlas-speed-report/1", "atlas-speed-report/1 {" + "[" * 50000 + "}",
                                  "atlas-speed-report/1 [1]", "x" * 70000 + "atlas-speed-report/1"])
def test_junk_is_rejected(text):
    assert cr.check(text, [], TODAY)[0] == "reject"


@pytest.mark.parametrize("change,word", [
    (lambda r: r["results"][1]["tok_s"].update(tg128=[90.0, 91.0, 90.5]), "memory"),      # 225 GB/s on an M2
    (lambda r: r["results"][0]["tok_s"].update(tg128=[20.0, 21.0, 20.5]), "larger model"),
    (lambda r: r["results"][0]["tok_s"].update(tg128=[120.0, 120.0, 120.0]), "exactly"),
    (lambda r: r["results"][0]["tok_s"].update(pp512=[50.0, 51.0, 52.0]), "slower than writing"),
])
def test_odd_results_wait_for_a_person(change, word):
    r = report()
    change(r)
    v, reasons, _ = verdict(r)
    assert v == "hold" and any(word in x for x in reasons)


def test_sender_and_history_checks():
    r = report()
    assert verdict(r, account_days=3)[0] == "hold"
    assert verdict(r, recent=5)[0] == "hold"
    assert verdict(r, [r])[0] == "reject"  # exact repeat
    slow = copy.deepcopy(r)
    for x in slow["results"]:
        x["tok_s"] = {k: [v / 5 for v in vs] for k, vs in x["tok_s"].items()}
    assert verdict(slow, [r])[0] == "hold"


def test_decisions_wait_for_a_person_unless_switched_to_auto():
    d, r = handle_issue.decide, report()
    for mode in ("", "review", "anything"):
        assert d("accept", [], r, mode, False, [], 0)[0] == "hold"
    assert d("accept", [], r, "auto", False, [], 0) == ("accept", [])
    assert d("hold", ["odd"], r, "auto", False, [], 0) == ("hold", ["odd"])
    held = handle_issue.comment("hold", ["odd"], handle_issue.code_of(r))
    assert d("hold", ["odd"], r, "", True, [held], 0)[0] == "accept"
    changed = copy.deepcopy(r)
    changed["results"][0]["tok_s"]["tg128"][0] += 1
    assert d("accept", [], changed, "", True, [held], 0)[0] == "hold"   # edited after the check
    assert d("accept", [], r, "", True, [], 0)[0] == "hold"             # approved before any check
    assert d("reject", ["bad"], None, "", True, [held], 0)[0] == "reject"
    assert d("accept", [], r, "auto", False, ["x"] * 5, 0)[0] == "ignore"
    assert d("accept", [], r, "auto", False, [], 40)[0] == "ignore"


def test_save_step_checks_again(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "result").mkdir()
    bad = report(cpu="<b>")
    (tmp_path / "result/verdict.json").write_text(json.dumps({"verdict": "accept", "issue": 1, "report": bad, "replaces": []}))
    with pytest.raises(SystemExit):
        handle_issue.do_add()


def test_workflow_never_puts_issue_text_in_a_command():
    import re

    import yaml
    text = (ROOT / ".github/workflows/speed-report.yml").read_text()
    flow = yaml.safe_load(text)
    assert flow["permissions"] == {} and "${{ secrets" not in text
    assert flow["jobs"]["check"]["permissions"] == {"contents": "read", "issues": "write"}
    assert flow["jobs"]["save"]["permissions"] == {"contents": "write"}
    for job in flow["jobs"].values():
        for step in job["steps"]:
            assert "${{" not in step.get("run", "")
        for expr in re.findall(r"\$\{\{(.*?)\}\}", json.dumps(job)):
            assert expr.strip() in {"github.token", "github.repository", "github.event.issue.number", "vars.SPEED_REPORTS",
                                    "steps.check.outputs.verdict"}, expr


def test_store_replaces_the_same_computer_of_the_same_sender(tmp_path):
    p = tmp_path / "r.jsonl"
    reports.add(report(), 1, p)
    reports.add(report(ram_gb=8.0), 2, p, replaces=(1,))  # another computer
    reports.add(report(), 3, p)                           # another sender
    kept = reports.add(report(), 4, p, replaces=(1, 2))
    assert [o["issue"] for o in kept] == [2, 3, 4]
    assert all(o["evidence_level"] == "USER-REPORTED" for o in reports.load(p))


def test_rows_and_site_table(tmp_path):
    kept = reports.add(report(), 7, tmp_path / "r.jsonl")
    rows = reports.rows(kept)
    assert {r["test"] for r in rows} == {"pp512", "tg128"} and len(rows) == 4
    assert rows[1]["value_mean"] == 120.2 and rows[1]["n_ctx"] == 128 and rows[1]["evidence_level"] == "USER-REPORTED"
    t = reports.site_table(kept)
    assert t["reports"] == 1 and [r["write"] for r in t["rows"]] == [120.2, 27.2]


def test_stored_reports_stay_apart_from_measurements():
    for f in ("tools/refresh_new_models.py", "tools/coverage_audit.py"):
        text = (ROOT / f).read_text()
        assert "user_speeds" not in text and "results/community" not in text


def test_committed_reports_are_valid():
    for o in reports.load():
        r = {k: v for k, v in o.items() if k not in ("issue", "evidence_level")}
        assert o["evidence_level"] == reports.LEVEL and not cr.errors(r, dt.date.fromisoformat(r["date"]))


FAKE = """#!{py}
import json, sys
a = sys.argv
if "-v" in a:
    print("load_tensors: loading model tensors (load_mode = mmap)", file=sys.stderr)
    print("load_tensors:   CPU_Mapped model buffer size =   121.72 MiB", file=sys.stderr)
    print("load_tensors:   CPU_Mapped model buffer size =     3.28 MiB", file=sys.stderr)
    print("load_tensors:   CPU_REPACK model buffer size =   204.75 MiB", file=sys.stderr)
    print("llama_kv_cache:        CPU KV buffer size =    56.00 MiB", file=sys.stderr)
    print("sched_reserve:        CPU compute buffer size =   298.50 MiB", file=sys.stderr)
val = lambda f: int(a[a.index(f) + 1]) if f in a else 0
base = dict(build_number=1, build_commit="abc", backends="CPU", n_threads=4, n_batch=2048, n_ubatch=512, type_k="f16",
            type_v="f16", flash_attn=False, use_mmap=True, gpu_info="")
out = []
if val("-p"): out.append(dict(base, n_prompt=val("-p"), n_gen=0, samples_ts=[100.0, 101.0, 102.0]))
if val("-n"): out.append(dict(base, n_prompt=0, n_gen=val("-n"), samples_ts=[20.0, 20.1, 20.2]))
print(json.dumps(out))
"""


@pytest.mark.skipif(sys.platform == "win32", reason="the stand-in program is a script")
def test_whole_run_with_a_stand_in_for_llama_bench(tmp_path, monkeypatch, capsys):
    exe = tmp_path / "llama-bench"
    exe.write_text(FAKE.replace("{py}", sys.executable))
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setenv("ATLAS_SPEEDTEST_HOME", str(tmp_path / "cache"))

    def fetched(url, dest, digest, label):
        dest.write_bytes(b"x")
        return dest

    monkeypatch.setattr(st, "fetch", fetched)
    opened = []
    monkeypatch.setattr(st.webbrowser, "open", lambda u: opened.append(u) or True)
    answers = iter(["n", "y"])
    monkeypatch.setattr("builtins.input", lambda q: next(answers))
    args = ["--mode", "quick", "--yes", "--cpu-only", "--llama-bench", str(exe), "--out", str(tmp_path / "r.json")]
    assert st.main(args) == 0
    assert not opened and "Nothing was sent" in capsys.readouterr().out
    assert st.main(args) == 0
    query = urllib.parse.parse_qs(urllib.parse.urlsplit(opened[0]).query)
    sent = json.loads(query["report"][0])
    assert sent == json.loads((tmp_path / "r.json").read_text())
    assert sent["results"][0]["buffers_mib"] == {"model": 329.8, "kv": 56.0, "compute": 298.5}
    assert sent["settings"]["mmap"] is True
    assert not cr.errors(sent, dt.datetime.now(dt.timezone.utc).date())
    assert not list((tmp_path / "cache").glob("*.gguf"))  # models are deleted afterwards


def test_windows_never_uses_the_amx_library_that_crashes(tmp_path, monkeypatch):
    monkeypatch.setattr(st.platform, "system", lambda: "Windows")
    monkeypatch.setattr(st.platform, "machine", lambda: "AMD64")
    home = tmp_path / f"llama-{st.LLAMA_BUILD}-win-cpu-x64"
    home.mkdir()
    for name in ("llama-bench.exe", "ggml-cpu-icelake.dll", "ggml-cpu-sapphirerapids.dll"):
        (home / name).touch()
    for _ in range(2):  # an unpacked copy from an earlier run is cleaned too
        assert st.get_llama_bench(tmp_path, False) == home / "llama-bench.exe"
        assert sorted(p.name for p in home.iterdir()) == ["ggml-cpu-icelake.dll", "llama-bench.exe"]


def test_the_longest_report_still_fits_or_is_pasted():
    r = report()
    r["results"] = [dict(r["results"][0], model=k.split(":")[0], quant=k.split(":")[1], context_before=d)
                    for k in st.MODELS for d in (0, 4096)] * 2
    assert len(st.form_url(r)) > 1000  # may pass MAX_URL; share() then asks to paste the file


def test_model_list_is_complete():
    for k, m in st.MODELS.items():
        assert len(m["sha256"]) == 64 and len(m["revision"]) == 40 and m["bytes"] > 1e8 and m["file"].endswith(".gguf"), k
    assert all(len(d) == 64 for _, d in st.LLAMA_FILES.values())
