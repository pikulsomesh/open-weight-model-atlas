"""The committed atlas is compressed (pipeline/atlas_file.py): round trip, and no reader mistakes a missing unpack for an empty atlas."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from pipeline import atlas_file as af  # noqa: E402

DATA = {"references": [{"sub_area": "text.chat", "metric": "m", "frontier": "overall", "model_id": "o/m"}],
        "records": [{"model_id": "o/m\u00e9", "quant_method": "none"}], "cells": []}


@pytest.fixture
def only_gz(tmp_path):
    """A checkout where nobody ran unpack."""
    p = tmp_path / "site" / "data" / "atlas.json"
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps(DATA, ensure_ascii=False))
    af.pack(p)
    p.unlink()
    return p


def test_round_trip_is_exact_and_repeatable(only_gz):
    first = af.packed(only_gz).read_bytes()
    assert af.unpack(only_gz) is True and json.loads(only_gz.read_text()) == DATA
    assert af.unpack(only_gz) is False                      # nothing to do the second time
    os.utime(only_gz, (1, 1))
    assert af.pack(only_gz).read_bytes() == first           # same data, same bytes, whatever the date
    assert not list(only_gz.parent.glob("*.tmp"))


def test_unpack_keeps_a_newer_local_build(only_gz):
    only_gz.write_text("{}")
    os.utime(af.packed(only_gz), (1, 1))
    with pytest.raises(SystemExit, match="newer"):
        af.unpack(only_gz)
    assert only_gz.read_text() == "{}"
    assert af.unpack(only_gz, force=True) and json.loads(only_gz.read_text()) == DATA
    only_gz.write_text("{}")                                # older than the .gz: a pull brought new data
    os.utime(only_gz, (1, 1))
    assert af.unpack(only_gz) and json.loads(only_gz.read_text()) == DATA


def test_present(only_gz, tmp_path):
    assert af.present(tmp_path / "none.json") is False
    with pytest.raises(SystemExit, match="unpack"):
        af.present(only_gz)
    assert af.load(only_gz) == DATA                         # the kit and router read the .gz themselves
    af.unpack(only_gz)
    assert af.present(only_gz) is True and af.load(only_gz) == DATA


def test_readers_stop_when_only_the_gz_is_there(only_gz, monkeypatch, tmp_path):
    import watch_releases

    from pipeline import ingest_hf, validate
    monkeypatch.setattr(ingest_hf, "ROOT", tmp_path)
    with pytest.raises(SystemExit, match="unpack"):
        ingest_hf.previous_atlas()
    with pytest.raises(SystemExit, match="unpack"):         # before any request to the Hub
        watch_releases.main(["--atlas", str(only_gz), "--out", str(tmp_path / "out")])
    monkeypatch.setattr(validate, "ATLAS", only_gz)
    with pytest.raises(SystemExit, match="unpack"):
        validate.main()


def test_no_script_tests_for_the_atlas_without_present():
    """New code that treats a missing atlas.json as "no atlas yet" must call present()."""
    bad = [f"{p.relative_to(ROOT)}: {line.strip()}" for d in ("pipeline", "tools", "paper", "router", "kit")
           for p in (ROOT / d).rglob("*.py") if p.name != "atlas_file.py"
           for line in p.read_text().splitlines()
           if re.search(r"(?i)(atlas[\w.]*\)?|\bprev|\blive)\.(exists|is_file)\(\)", line) and "packed(" not in line]
    assert not bad, bad


def test_validate_catches_a_stale_gz(only_gz):
    from pipeline import validate
    af.unpack(only_gz)
    r = validate.Report()
    validate.check_packed(r, only_gz)
    assert not r.errors
    only_gz.write_text("{}")
    validate.check_packed(r, only_gz)
    assert len(r.errors) == 1 and "differ" in r.errors[0]


def test_site_build_stops_without_an_atlas(tmp_path):
    (tmp_path / "pipeline").mkdir()
    (tmp_path / "site").mkdir()
    for f in ("pipeline/__init__.py", "pipeline/atlas_file.py"):
        (tmp_path / f).write_text((ROOT / f).read_text())
    p = subprocess.run(["bash", str(ROOT / "tools/build_site.sh"), "_site"], cwd=tmp_path, capture_output=True, text=True)
    assert p.returncode != 0 and "atlas.json.gz not found" in p.stderr and not (tmp_path / "_site").exists()


def test_every_workflow_job_that_reads_the_atlas_unpacks_it():
    import yaml
    pinned = {"snapshot-correct.yml", "offline-rebuild.yml", "release-snapshot.yml"}   # work on (or name) old commits that hold the plain file
    fine = {"tools/build_site.sh",             # unpacks the file itself
            "tools/check_anonymity.py",        # only names it
            "tools/freeze_snapshot.py",        # reads it from git, in either form
            "tools/build_release.py", "tools/check_release_rebuild.py"}   # write and read the copy inside the release package
    direct = re.compile(r"site/data/atlas\.json\b(?!\.gz)|make (build|validate|ingest)|atlas_offline")
    called = re.compile(r"[\w./-]+\.(?:py|sh|mjs)\b|(?<=-m )(?:pipeline|tools)\.\w+")

    def reads(run):
        if direct.search(run):
            return True
        for name in called.findall(run):
            script = ROOT / (name if "/" in name else name.replace(".", "/") + ".py")
            if name not in fine and script.is_file() and "atlas.json" in script.read_text():
                return True
        return False

    for f in sorted((ROOT / ".github/workflows").glob("*.yml")):
        if f.name in pinned:
            continue
        for name, job in yaml.safe_load(f.read_text())["jobs"].items():
            runs = [re.sub(r"python3 -m pipeline\.atlas_file unpack", "UNPACK", s.get("run", "")) for s in job.get("steps", [])]
            first = next((i for i, r in enumerate(runs) if reads(r)), None)
            if first is not None:
                assert any("UNPACK" in r for r in runs[:first]), f"{f.name}: job {name} reads the atlas before unpacking it"
