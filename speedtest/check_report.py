"""Checks for speed reports sent through the GitHub form. Standard library only.

A report is text from a stranger: it is parsed as data, never run, and never echoed back. The
result is one of
  accept   valid and plausible
  hold     valid, but odd enough that a maintainer should look
  reject   not a report this test can produce; the reasons are written on the issue
No check can prove that a number is honest. They catch mistakes, junk and implausible values.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import re
import statistics

try:
    from speedtest.atlas_speedtest import BACKENDS, MODELS, MODES, REPEATS, SCHEMA
except ImportError:  # run as a script from this folder
    from atlas_speedtest import BACKENDS, MODELS, MODES, REPEATS, SCHEMA

MAX_CHARS = 60000
# The first character is a letter or digit, so a spreadsheet never reads a name as a formula.
HARDWARE = re.compile(r"[A-Za-z0-9][A-Za-z0-9 .,()+/_-]{1,79}\Z")
OS = re.compile(r"(macOS|Windows|Linux)[A-Za-z0-9 .,()+/_-]{0,60}\Z")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,19}\Z")

# Published peak memory bandwidth of Apple chips, GB/s. Writing one token reads the whole file once,
# so speed x file size cannot exceed it. Variants of one chip differ; the highest is listed.
APPLE_BW = {"M1": 68.3, "M1 Pro": 204.8, "M1 Max": 409.6, "M1 Ultra": 819.2, "M2": 102.4, "M2 Pro": 204.8,
            "M2 Max": 409.6, "M2 Ultra": 819.2, "M3": 102.4, "M3 Pro": 153.6, "M3 Max": 409.6, "M3 Ultra": 819.2,
            "M4": 120, "M4 Pro": 273, "M4 Max": 546}
CEILING = {"cpu": 700.0, "gpu": 2000.0}  # above any consumer processor or graphics card, GB/s


def extract(body: str):
    """The JSON object inside an issue body, or None."""
    if not body or len(body) > MAX_CHARS or SCHEMA not in body:
        return None
    start, end = body.find("{"), body.rfind("}")
    try:
        found = json.loads(body[start:end + 1])
    except (ValueError, RecursionError):
        return None
    return found if isinstance(found, dict) else None


def _num(x, lo, hi) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and lo <= x <= hi


def _text(x, rx) -> bool:
    return isinstance(x, str) and bool(rx.match(x))


TOP = {"schema", "test_version", "mode", "date", "machine", "engine", "settings", "results"}
MACHINE = {"os", "arch", "cpu", "cores_physical", "cores_logical", "ram_gb", "ram_free_gb", "swap_in_use", "gpu",
           "gpu_cores", "vram_gb", "unified_memory", "power"}
ENGINE = {"llama_cpp_build", "commit", "own_build"}
SETTINGS = {"n_batch", "n_ubatch", "type_k", "type_v", "flash_attn", "mmap"}
RESULT = {"model", "quant", "device", "backend", "threads", "context_before", "tok_s", "peak_mem_gb", "buffers_mib"}


def errors(r: dict, today: dt.date) -> list[str]:
    """Reasons this cannot be a report from the test. Messages name fields, never the sender's text."""
    e = []

    def need(ok, msg):
        if not ok and msg not in e:
            e.append(msg)

    parts = {"machine": MACHINE, "engine": ENGINE, "settings": SETTINGS}
    if not set(r) <= TOP or not TOP <= set(r) or any(not isinstance(r[k], dict) for k in parts):
        return ["The report is missing parts, or has parts the test does not write."]
    if set(r["machine"]) != MACHINE or set(r["engine"]) != ENGINE or not set(r["settings"]) <= SETTINGS:
        return ["The report has fields that the test does not write, or lacks some that it does."]
    m, eng, st = r["machine"], r["engine"], r["settings"]
    need(r["schema"] == SCHEMA, "The report format is not the current one.")
    need(_text(r["test_version"], WORD), "The test version is not readable.")
    need(isinstance(r["mode"], str) and r["mode"] in MODES, "The test mode is not known.")
    try:
        day = dt.date.fromisoformat(r["date"])
        need(-1 <= (today - day).days <= 90, "The date must be within the last 90 days.")
    except (TypeError, ValueError):
        need(False, "The date is not readable.")
    need(_text(m.get("os"), OS), "The operating system is not readable.")
    need(m.get("arch") in ("x86_64", "arm64"), "The processor type must be x86_64 or arm64.")
    need(_text(m.get("cpu"), HARDWARE), "The processor name is missing or not readable.")
    need(m.get("gpu") is None or _text(m["gpu"], HARDWARE), "The graphics name is not readable.")
    need(_num(m.get("ram_gb"), 1, 4096), "The memory size is missing or out of range.")
    for k, hi in (("ram_free_gb", 4096), ("vram_gb", 1024), ("cores_physical", 1024), ("cores_logical", 1024),
                  ("gpu_cores", 100000)):
        need(m.get(k) is None or _num(m[k], 0, hi), f"machine.{k} is out of range.")
    need(m.get("power") in (None, "mains", "battery"), "machine.power is not known.")
    need(m.get("swap_in_use") in (None, True, False), "machine.swap_in_use is not known.")
    need(m.get("unified_memory") in (True, False), "machine.unified_memory is not known.")
    need(eng.get("llama_cpp_build") is None or _num(eng["llama_cpp_build"], 0, 10 ** 6), "The llama.cpp build is not readable.")
    need(eng.get("commit") == "" or _text(eng.get("commit"), WORD), "The llama.cpp commit is not readable.")
    need(eng.get("own_build") in (True, False), "engine.own_build is not known.")
    for k in ("n_batch", "n_ubatch"):
        need(st.get(k) is None or _num(st[k], 1, 10 ** 6), f"settings.{k} is out of range.")
    for k in ("type_k", "type_v"):
        need(st.get(k) is None or _text(st[k], WORD), f"settings.{k} is not readable.")
    for k in ("flash_attn", "mmap"):
        need(st.get(k) is None or isinstance(st[k], bool) or _num(st[k], -1, 2), f"settings.{k} is not known.")
    rows = r["results"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= 4 * len(MODELS):
        return e + ["The list of results is empty or too long."]
    seen = set()
    for x in rows:
        if not isinstance(x, dict) or not RESULT - {"buffers_mib"} <= set(x) <= RESULT:
            need(False, "A result has fields that the test does not write, or lacks some that it does.")
            continue
        key = f"{x.get('model')}:{x.get('quant')}"
        need(key in MODELS, "A result names a model that is not in the test.")
        need(x.get("device") in ("cpu", "gpu") and isinstance(x.get("backend"), str) and x["backend"] in BACKENDS
             and (x["device"] == "cpu") == (x["backend"] == "llama_cpp_cpu"), "A result has an unknown device or backend.")
        need(x.get("threads") is None or _num(x["threads"], 1, 1024), "The number of threads is out of range.")
        need(_num(x.get("context_before"), 0, 4096) and x["context_before"] in (0, 4096), "A result has an unknown text length.")
        need(x.get("peak_mem_gb") is None or _num(x["peak_mem_gb"], 0, 1024), "The peak memory is out of range.")
        b = x.get("buffers_mib", {})
        need(isinstance(b, dict) and set(b) <= {"model", "kv", "compute"} and all(_num(v, 0, 10 ** 6) for v in b.values()),
             "The memory sizes are not readable.")
        t = x.get("tok_s")
        want = {"tg128"} if x.get("context_before") else {"pp512", "tg128"}
        need(isinstance(t, dict) and set(t) == want and all(
            isinstance(v, list) and len(v) == REPEATS and all(_num(s, 0.001, 10 ** 6) for s in v) for v in t.values()),
            f"Each speed needs {REPEATS} positive numbers.")
        ident = (key, str(x.get("device")), str(x.get("context_before")))
        need(ident not in seen, "The same test appears twice.")
        seen.add(ident)
    return e


def med(r: dict, x: dict, test: str) -> float:
    return statistics.median(x["tok_s"][test])


def apple_limit(cpu: str):
    m = re.search(r"Apple (M\d+(?: (?:Pro|Max|Ultra))?)", cpu)
    return APPLE_BW.get(m.group(1)) if m else None


def oddities(r: dict, others: list[dict]) -> list[str]:
    """Reasons a person should look first. `others` are the reports already accepted."""
    odd = []
    size = {k: v["bytes"] for k, v in MODELS.items()}
    short = {}
    for x in r["results"]:
        key = f"{x['model']}:{x['quant']}"
        tg = med(r, x, "tg128")
        limit = apple_limit(r["machine"]["cpu"]) or CEILING[x["device"]]
        if tg * size[key] / 1e9 > limit * 1.05:
            odd.append("A writing speed is higher than the memory of this computer allows.")
        if "pp512" in x["tok_s"] and med(r, x, "pp512") < 0.8 * tg:
            odd.append("Reading is slower than writing, which is unusual.")
        if any(len(set(v)) == 1 for v in x["tok_s"].values()):
            odd.append("Repeated runs gave exactly the same speed.")
        if any(max(v) > 3 * min(v) for v in x["tok_s"].values()):
            odd.append("Repeated runs differ more than threefold; other programs may have been running.")
        if size[key] / 1e9 > r["machine"]["ram_gb"] and not r["machine"]["vram_gb"]:
            odd.append("A model is larger than the memory of this computer.")
        if not x["context_before"]:
            short[key, x["device"]] = tg
    for (a, da), va in short.items():
        for (b, db), vb in short.items():
            # Same precision and device: a file more than 1.5 times larger should not be faster.
            if da == db and a.split(":")[1] == b.split(":")[1] and size[a] > 1.5 * size[b] and va > 1.1 * vb:
                odd.append("A larger model ran faster than a smaller one.")
    for x in r["results"]:
        if x["context_before"]:
            tg = short.get((f"{x['model']}:{x['quant']}", x["device"]))
            if tg and med(r, x, "tg128") > 1.25 * tg:
                odd.append("Writing after a long text was faster than after none.")
    for o in others:
        if o["machine"]["cpu"] != r["machine"]["cpu"] or o["machine"]["gpu"] != r["machine"]["gpu"]:
            continue
        old = {(x["model"], x["quant"], x["backend"]): med(o, x, "tg128") for x in o["results"] if not x["context_before"]}
        for x in r["results"]:
            was = old.get((x["model"], x["quant"], x["backend"]))
            if was and not x["context_before"] and not 1 / 3 < med(r, x, "tg128") / was < 3:
                odd.append("The speeds are more than three times away from an earlier report for the same hardware.")
    return sorted(set(odd))


def same_values(a: dict, b: dict) -> bool:
    pick = lambda r: [r["machine"]["cpu"], [x["tok_s"] for x in r["results"]]]  # noqa: E731
    return pick(a) == pick(b)


def check(body: str, others: list[dict], today: dt.date | None = None, account_days: int | None = None,
          recent: int = 0) -> tuple[str, list[str], dict | None]:
    """(verdict, reasons, report). `account_days`: age of the sender's GitHub account;
    `recent`: speed reports from that account in the last 7 days, not counting this one."""
    r = extract(body)
    if r is None:
        return "reject", ["No readable report was found. Please paste the whole atlas-speed-report.json file."], None
    try:
        bad = errors(r, today or dt.datetime.now(dt.timezone.utc).date())
    except (TypeError, KeyError, AttributeError, OverflowError):  # a value of a type no field can have
        bad = ["The report has a value of the wrong kind."]
    if bad:
        return "reject", bad, None
    if any(same_values(r, o) for o in others):
        return "reject", ["This exact result is already in the atlas."], None
    odd = oddities(r, others)
    if account_days is not None and account_days < 14:
        odd.append("The GitHub account is less than two weeks old.")
    if recent >= 5:
        odd.append("There are already five reports from this account this week.")
    return ("hold" if odd else "accept"), odd, r
