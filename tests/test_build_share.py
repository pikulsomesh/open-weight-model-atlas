"""tools/build_share.py: task pages, link-preview tags and sitemap."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_share", ROOT / "tools/build_share.py")
share = importlib.util.module_from_spec(spec)
spec.loader.exec_module(share)


def pick(m, s, ev="PUBLISHED"):
    return {"m": m, "s": s, "ev": ev, "p": 1.7, "mem": 2.0}


def site(tmp_path, scope="open_sota"):
    (tmp_path / "data/atlas").mkdir(parents=True)
    (tmp_path / "labels.js").write_text((ROOT / "site/labels.js").read_text())
    kits = {"cpu_4c_16g|commercial": {"routes": {"speech.asr": [pick("org/a<b", 90, "MEASURED")]}},
            "cpu_4c_16g|any": {"routes": {"speech.asr": [pick("org/free", 95)]}}}
    meta = {"tiers": [{"id": "cpu_4c_16g", "name": "PC"}], "areas": [{"id": "speech", "name": "Speech", "sub_areas": [
        {"id": "speech.asr", "name": "ASR"}, {"id": "speech.tts", "name": "TTS"}]}]}
    (tmp_path / "data/kits.json").write_text(json.dumps({"atlas_snapshot": "2026-12-21", "kits": kits}))
    (tmp_path / "data/meta.json").write_text(json.dumps(meta))
    (tmp_path / "data/atlas/index.json").write_text(json.dumps({"references": [
        {"sub_area": "speech.asr", "frontier": "overall", "reference_scope": scope}]}))
    return tmp_path


def test_task_page(tmp_path):
    out = site(tmp_path, "measured_edge")
    # Only tasks with a scored model that fits get a page.
    assert share.task_pages(out) == ["tasks/index.html", "tasks/speech-to-text.html"]
    html = (out / "tasks/speech-to-text.html").read_text()
    assert "Small open models for speech to text" in html and "a laptop or PC with 16 GB of memory" in html
    assert "a&lt;b" in html and "a<b" not in html
    assert "tested by us" in html and "the best small model we tested" in html
    assert "With no limit on the license, <strong>free</strong>" in html
    assert "<h2>Speech</h2>" in (out / "tasks/index.html").read_text()


def test_every_task_and_device_name_is_read():
    text = (ROOT / "site/labels.js").read_text()
    assert len(share.js_map(text, "TASKS")) == 24
    assert set(share.DEVICES) <= set(share.js_devices(text))


def test_tags_and_sitemap(tmp_path):
    (tmp_path / "demo").mkdir()
    page = '<html><head><title>T "q"</title><meta name="description" content="D"></head><body></body></html>'
    for f in ("index.html", "model.html", "demo/index.html"):
        (tmp_path / f).write_text(page)
    (tmp_path / "config.js").write_text('x = {\n  siteUrl: "https://example.org/atlas/",\n}')
    run = [sys.executable, str(ROOT / "tools/build_share.py"), str(tmp_path), "--tags"]
    subprocess.run(run, check=True)
    home, model = (tmp_path / "index.html").read_text(), (tmp_path / "model.html").read_text()
    assert '<link rel="canonical" href="https://example.org/atlas/">' in home and "application/ld+json" in home
    assert 'content="T &quot;q&quot;"' in home and "https://example.org/atlas/share.png" in home
    assert "canonical" not in model and "og:url" not in model and 'og:title' in model
    sitemap = (tmp_path / "sitemap.xml").read_text()
    assert "https://example.org/atlas/demo/<" in sitemap and "model.html" not in sitemap
