import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import anonymize_repo as ar  # noqa: E402

RULES = """
branch: b
frozen: false
exclude: [secret/*, CITATION.cff]
relocate: {.github/: ci/}
readme_note: Anonymized copy.
replace:
  - ['https?://github\\.com/alice/proj/actions/runs/(\\d+)', '{repo}#ci-run-\\1']
  - ['https?://github\\.com/alice/proj/(?:tree|blob)/[^/\\s"'')]+/', '{repo}/']
  - ['https?://github\\.com/alice/proj', '{repo}']
  - ['alice', 'anonymous']
placeholders: {repo: 'https://anon.example/r/x', site: 'https://site.example'}
forbid: ['(?i)alice']
"""


def _repo(tmp_path: Path) -> Path:
    src = tmp_path / "src"
    (src / "site").mkdir(parents=True)
    (src / "secret").mkdir()
    (src / ".github" / "workflows").mkdir(parents=True)
    (src / "README.md").write_text("# Proj\nhttps://github.com/alice/proj\n")
    (src / "a.json").write_text('{"u": "https://github.com/alice/proj/actions/runs/42", '
                                '"v": "https://github.com/alice/proj/blob/main/x.csv"}')
    (src / "secret" / "notes.md").write_text("alice")
    (src / "CITATION.cff").write_text("alice")
    (src / ".github" / "workflows" / "w.yml").write_text("name: w")
    (src / "site" / "config.js").write_text('repoUrl: "https://github.com/alice/proj"')
    (src / "img.bin").write_bytes(b"\x00\x01ALICE\x00")
    subprocess.run(["git", "init", "-q"], cwd=src, check=True)
    subprocess.run(["git", "add", "-A"], cwd=src, check=True)
    return src


@pytest.fixture
def rules(tmp_path, monkeypatch):
    p = tmp_path / "rules.yaml"
    p.write_text(RULES)
    monkeypatch.delenv("ANON_REPO_URL", raising=False)
    monkeypatch.setenv("ANON_EXTRA_TERMS", "Secret Corp\n")
    return ar.load_rules(p)


def test_scrub_and_layout(tmp_path, rules):
    src = _repo(tmp_path)
    (src / "b.md").write_text("Made at secret corp.")
    subprocess.run(["git", "add", "-A"], cwd=src, check=True)
    out = tmp_path / "out"
    stats = ar.anonymize(src, out, rules)
    assert stats["excluded"] == 2
    assert not (out / "secret").exists() and not (out / "CITATION.cff").exists()
    assert (out / "ci" / "workflows" / "w.yml").exists() and not (out / ".github").exists()
    j = (out / "a.json").read_text()
    assert "https://anon.example/r/x#ci-run-42" in j and "https://anon.example/r/x/x.csv" in j
    assert (out / "README.md").read_text().startswith("> Anonymized copy.")
    assert (out / "b.md").read_text() == "Made at [redacted]."
    assert "alice" not in (out / "site" / "config.js").read_text()
    # The binary file is copied unchanged and caught by the scan.
    bad = ar.find_forbidden(out, rules)
    assert bad == ["img.bin:1: 'ALICE'"]


def test_real_rules_load():
    r = ar.load_rules()
    assert r["branch"] and r["frozen"] in (True, False)
    assert all(p.pattern for p in r["compiled_forbid"])


def test_real_rules_drop_author_notes_and_missing_folders():
    r = ar.load_rules()
    text = ("<h1>A</h1>\n  <!-- AUTHOR-REWRITE: a draft,\n  over two lines. -->\n<p>B</p>\n"
            "| `submission/` | Anonymous copies |\n| `tools/` | Scripts |\n")
    assert ar.scrub(text, r) == "<h1>A</h1>\n<p>B</p>\n| `tools/` | Scripts |\n"


def test_every_author_name_in_the_citation_file_is_forbidden():
    """A name added to a new file must stop the sync, not reach the anonymous copy."""
    cff = ar.yaml.safe_load((ar.ROOT / "CITATION.cff").read_text())
    r = ar.load_rules()
    for a in cff["authors"]:
        for name in (a["family-names"], a["given-names"]):
            assert any(p.search(name) for p in r["compiled_forbid"]), "author name missing from the forbid list"
            assert not any(p.search(ar.scrub(f"{a['given-names']} {a['family-names']}, {name}", r))
                           for p in r["compiled_forbid"])
