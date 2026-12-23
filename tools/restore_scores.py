"""Fetch the benchmark scores that the atlas release leaves out, and put them back into the snapshot.

The release may not republish the scores of some leaderboards, so it leaves them empty. This script reads them from
their own sources, recomputes everything that follows from them, and writes the complete snapshot only if its SHA-256
is the one the release cites.

    python tools/restore_scores.py restore --public atlas-2026-12.2.json --out atlas-2026-12.2-full.json
    python tools/restore_scores.py restore --public atlas-2026-12.2.json --check      report on each source, write nothing
        --save-dir DIR    also keep the downloaded source files
        --from-dir DIR    use files from DIR instead of downloading them (names: "save_as" in release/restore/*.json)

Needs this repository's pipeline/ and config/ and the packages of pyproject.toml. Set HF_TOKEN if Hugging Face limits
you. The scores keep their sources' terms: read them before you pass anything on.

Maintainers, for a new snapshot (raw = the unpacked raw inputs of its build):
    python tools/restore_scores.py pin --snapshot 2026-12.2 --raw raw

release/restore/<snapshot>.json holds addresses, row names and checksums, never a score. A checksum of one score, or of
a few, could be turned back into the scores by trying values, so sources with fewer than MIN_DIGEST scores have only
the checksum of the pinned file.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import fnmatch
import gzip
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
PINS = ROOT / "release" / "restore"
HF = "https://huggingface.co"
MIN_DIGEST = 20
MIN_COVERAGE = 0.5           # pipeline/normalize.py: a normalized score needs half of its task's metric weight
FIXED = re.compile(r"/[0-9a-f]{40}/|web\.archive\.org/web/\d{14}")      # an address whose content can't change
CHANGED = "some scores changed at the source"
Key = tuple[str, str]        # (model id, metric)


def sha(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def dump(atlas: dict) -> bytes:
    return json.dumps(atlas, ensure_ascii=False, separators=(",", ":")).encode()


def digest(values: dict[Key, float]) -> str:
    """One checksum over all of a source's scores."""
    return sha("".join(f"{m}\t{k}\t{v!r}\n" for (m, k), v in sorted(values.items())).encode())


# ------------------------------------------------------------------ the snapshot
def needed(public: dict) -> dict[Key, dict]:
    """{(model, metric): {source, settings}} for every raw score that was left out."""
    return {(r["model_id"], metric): {"source": sc["withheld"]["source"], "settings": sc["settings"]}
            for r in public["records"] for metric, sc in (r.get("raw_scores") or {}).items() if "withheld" in sc}


def fill(public: dict, values: dict[Key, float], taxonomy: dict) -> dict:
    """Undo tools/redistribution.py `redact`, in place. A reference is the raw score of the model it names, a
    normalized score follows from raw scores and references (pipeline/normalize.py), a cell copies its file's."""
    from pipeline.normalize import per_metric
    metrics, proxy = {}, {}
    for area in taxonomy["areas"]:
        for sa in area["sub_areas"]:
            metrics[sa["id"]] = {m["id"]: m for m in sa.get("primary_metrics") or []}
            proxy[sa["id"]] = sa.get("proxy_of") or sa["id"]
    originals: dict[str, dict] = {}
    for r in public["records"]:
        for metric, sc in (r.get("raw_scores") or {}).items():
            if sc.pop("withheld", None):
                sc["value"] = values[(r["model_id"], metric)]
        originals.setdefault(r["model_id"], r)          # a model's original weights come first
    refs = {}
    for ref in public["references"]:
        if ref.pop("withheld", None):
            ref["value"] = originals[ref["model_id"]]["raw_scores"][ref["metric"]]["value"]
        refs[(ref["sub_area"], ref["metric"], ref["frontier"])] = ref["value"]
    norm = {}
    for r in public["records"]:
        for task, ns in (r.get("norm_score") or {}).items():
            if ns.pop("withheld", None):
                sid = proxy[task]
                kept = "+retention" in ns["method"]     # the original's score times the share a compressed file keeps
                src = originals[r["model_id"]] if kept else r
                factor = r["quality_retained_pct"]["value"] / 100.0 if kept else 1.0
                total = sum(m.get("weight", 1.0) for m in metrics[sid].values())
                s = w = s_c = w_c = 0.0
                for mid, spec in metrics[sid].items():
                    if mid not in ns["components"]:
                        continue
                    raw, how, weight = src["raw_scores"][mid]["value"], (spec["kind"], spec["higher_is_better"]), spec.get("weight", 1.0)
                    v = round(min(100.0, per_metric(raw, refs[(sid, mid, "overall")], *how) * factor), 2)
                    ns["components"][mid] = v
                    s, w = s + weight * v, w + weight
                    best = refs.get((sid, mid, "commercial"))
                    if best is not None:
                        s_c += weight * min(100.0, per_metric(raw, best, *how) * factor)
                        w_c += weight
                enough = MIN_COVERAGE * total - 1e-9
                ns["value"] = round(s / w, 2) if w and w >= enough else None
                ns["value_commercial"] = round(s_c / w_c, 2) if w_c and w_c >= enough else None
            norm[(r["id"], task)] = (ns.get("value"), ns.get("value_commercial"))
    for c in public["cells"]:
        for e in [c, *(x for x in c.get("alternatives") or [] if isinstance(x, dict))]:
            if e.pop("withheld", None):
                rid = e.get("score_variant_id") or e.get("best_variant_id") or e.get("id") or e.get("variant_id")
                e["norm_score"], e["norm_score_commercial"] = norm[(rid, c["sub_area"])]
    return public


# ------------------------------------------------------------------ the sources
class Web:
    """Reads one pinned source. The pipeline's adapters call get(url) and get_json(url); they get the pinned file."""

    def __init__(self, pin: dict, from_dir: Path | None = None, save_dir: Path | None = None):
        self.pin, self.from_dir, self.save_dir, self.note, self.seen = pin, from_dir, save_dir, "", None

    down: set[str] = set()       # hosts that did not answer three times in a row; not asked again in this run

    def download(self, url: str) -> bytes | None:
        host = urllib.parse.urlparse(url).netloc
        if host in self.down:
            self.note = f"{host} does not answer"
            return None
        head = {"User-Agent": "atlas-restore-scores/1.0"}
        if os.environ.get("HF_TOKEN") and url.startswith(HF + "/"):
            head["Authorization"] = "Bearer " + os.environ["HF_TOKEN"]
        if os.environ.get("GITHUB_TOKEN") and url.startswith("https://api.github.com/"):
            head["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        for wait in (0, 3, 10):
            time.sleep(wait)
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=90) as r:
                    body = r.read()
                return gzip.decompress(body) if body[:2] == b"\x1f\x8b" else body    # archived copies come as stored
            except urllib.error.HTTPError as e:
                self.note = f"HTTP {e.code} from {url}"
                if e.code not in (429, 500, 502, 503, 504):
                    return None
            except OSError as e:
                self.note = f"{type(e).__name__} from {url}"
                if wait == 10:
                    self.down.add(host)
        return None

    def file(self, name: str, url: str) -> bytes | None:
        """A file by its saved name, else from its address."""
        saved = self.from_dir / name if self.from_dir else None
        body = saved.read_bytes() if saved and saved.exists() else self.download(url)
        if body is not None and self.save_dir:
            (self.save_dir / name).parent.mkdir(parents=True, exist_ok=True)
            (self.save_dir / name).write_bytes(body)
        return body

    def get(self, *_, **__) -> bytes | None:
        body = self.file(self.pin["save_as"], self.pin["url"])
        for url in self.pin.get("also", []) if body is None else []:
            body = self.file(self.pin["save_as"], url)
            if body is not None:
                self.note = f"read from {url}"
                break
        self.seen = sha(body) if body is not None else None
        return body

    def get_json(self, *_, **__):
        body = self.get()
        return json.loads(body) if body is not None else None


def model_index(body: bytes | None):
    """The evaluation table in a model card's header."""
    front = re.match(rb"\s*---\s*\n(.*?)\n---", body or b"", re.S)
    meta = yaml.safe_load(front.group(1).decode("utf-8", "replace")) if front else None
    return (meta or {}).get("model-index")


def read_cards(web: Web, src: dict) -> list[dict]:
    import pandas as pd
    import pipeline.ingest_benchmarks as adapters
    cards = []
    for model, rev in web.pin["revisions"].items():
        idx = model_index(web.file(f"model_cards/{model.replace('/', '__')}.md", f"{HF}/{model}/raw/{rev}/README.md"))
        if idx:
            cards.append({"model_id": model, "model_index": json.dumps(idx, default=str), "last_modified": ""})
    if not cards:
        return []
    raw = adapters.RAW
    with tempfile.TemporaryDirectory() as tmp:          # the adapter reads raw/models.parquet
        adapters.RAW = Path(tmp)
        try:
            pd.DataFrame(cards).to_parquet(Path(tmp) / "models.parquet")
            return adapters.adapter_model_index(web, src)
        finally:
            adapters.RAW = raw


def read_source(src: dict, web: Web) -> list[dict]:
    """Every row of a source, in the pipeline's long format. `src` is its entry in config/sources.yaml."""
    import pipeline.ingest_benchmarks as adapters
    if "revisions" in web.pin:
        return read_cards(web, src)
    return adapters.ADAPTERS[src["adapter"]](web, src)


def pick(rows: list[dict], names: list[list[str]], need: dict[Key, dict]) -> dict[Key, float]:
    """The score of each needed (model, metric) from the source row the snapshot used. If a name occurs more than once,
    the row with the recorded settings counts, then the better score, as in pipeline/normalize.py."""
    by_name: dict[Key, list[dict]] = {}
    for r in rows:
        by_name.setdefault((r["source_model"], r["metric"]), []).append(r)
    out = {}
    for model, metric, name in names:
        found = by_name.get((name, metric))
        if found and (model, metric) in need:
            same = [r for r in found if r["settings"] == need[(model, metric)]["settings"]] or found
            out[(model, metric)] = (max if same[0]["higher_is_better"] else min)(r["value"] for r in same)
    return out


def check(pin: dict, web: Web, got: dict[Key, float], need: dict[Key, dict]) -> str:
    """Why a source does not give back the snapshot's scores, or "" when it does."""
    if set(got) != set(need):
        return web.note or (f"{CHANGED}: {len(set(need) - set(got))} rows are missing" if got else "all rows are missing")
    if "digest" in pin:
        return "" if digest(got) == pin["digest"] else CHANGED
    return "" if web.seen == pin["sha256"] else "the file is not the pinned one"


def expected(pin: dict, why: str) -> bool:
    """The owner overwrites this file in place and has done so since the snapshot. Nothing is broken."""
    return why.startswith(CHANGED) and not FIXED.search(pin.get("url", "")) and "revisions" not in pin


def collect(public: dict, pins: dict, sources: dict, from_dir: Path | None, save_dir: Path | None):
    """(values, {source that failed: is that expected}). Prints counts, never a score."""
    import pipeline.ingest_benchmarks as adapters
    adapters.log = lambda *_: None
    need_all, config = needed(public), {s["id"]: s for s in sources["sources"]}
    unpinned = {e["source"] for e in need_all.values()} - {p["name"] for p in pins["sources"].values()}
    if unpinned:
        raise SystemExit(f"no address recorded for: {', '.join(sorted(unpinned))}")
    values, failed = {}, {}
    for sid, pin in pins["sources"].items():
        need = {k: e for k, e in need_all.items() if e["source"] == pin["name"]}
        web = Web(pin, from_dir, save_dir)
        try:
            got = pick(read_source(config[sid], web), pin["rows"], need)
        except Exception as e:  # noqa: BLE001 - a page that changed shape must not hide the other sources
            got, web.note = {}, f"the file could not be read ({type(e).__name__})"
        why = check(pin, web, got, need)
        note = why or (web.note if web.note.startswith("read from") else "")
        print(f"{'OK  ' if not why else 'OLD ' if expected(pin, why) else 'FAIL'} {pin['name']}: {len(got)} of {len(need)} scores{'; ' + note if note else ''}", flush=True)
        if why:
            failed[pin["name"]] = expected(pin, why)
        values.update(got)
    return values, failed


# ------------------------------------------------------------------ pinning a new snapshot
def pin_address(at: dict, date: str, web: Web) -> list[str]:
    """Addresses of a source's file as of a date, best first."""
    def ask(url: str):
        body = web.download(url)
        if body is None:
            raise SystemExit(web.note)
        return json.loads(body)

    if "github" in at:
        q = urllib.parse.urlencode({"path": at["path"], "until": f"{date}T23:59:59Z", "per_page": 1,
                                    **({"sha": at["branch"]} if "branch" in at else {})})
        commit = ask(f"https://api.github.com/repos/{at['github']}/commits?{q}")[0]["sha"]
        return [f"https://raw.githubusercontent.com/{at['github']}/{commit}/{at['path']}"]
    if "hf_dataset" in at:
        api = f"{HF}/api/datasets/{at['hf_dataset']}"
        rev = next(c["id"] for c in ask(f"{api}/commits/main?limit=1000") if c["date"][:10] <= date)
        paths = [f["path"] for f in ask(f"{api}/tree/{rev}?recursive=true") if fnmatch.fnmatch(f["path"], at["path"])]
        if len(paths) != 1:
            raise SystemExit(f"{at['hf_dataset']}: expected one file for {at['path']}, found {paths}")
        return [f"{HF}/datasets/{at['hf_dataset']}/resolve/{rev}/{paths[0]}"]
    q = urllib.parse.urlencode({"url": at["url"], "output": "json", "fl": "timestamp", "filter": "statuscode:200",
                                "to": date.replace("-", "") + "235959", "limit": -5})
    copies = json.loads(web.download(f"https://web.archive.org/cdx/search/cdx?{q}") or b"[]")[1:]
    return [f"https://web.archive.org/web/{t[0]}id_/{at['url']}" for t in reversed(copies)] + [at["url"]]


def pin(snap: str, raw: Path, sources: dict) -> dict:
    """Write down where each left-out score of a snapshot can be read again, and prove it by reading it."""
    import pandas as pd
    import pipeline.ingest_benchmarks as adapters
    from tools.build_release import load_snapshot
    from tools.redistribution import redact
    adapters.log = lambda *_: None
    spec = yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())[snap]
    want = {r["path"]: r["sha256"] for r in csv.DictReader((ROOT / spec["raw_manifest"]).open(), delimiter="\t")}
    for name in ("benchmarks_matched.parquet", "models.parquet"):
        if sha((raw / name).read_bytes()) != want[name]:
            raise SystemExit(f"raw/{name} is not the archived input of {snap}")
    matched, models = pd.read_parquet(raw / "benchmarks_matched.parquet"), pd.read_parquet(raw / "models.parquet")
    full = load_snapshot(ROOT / spec["file"])
    need_all = needed(redact(full, sources))
    values = {(r["model_id"], m): sc["value"] for r in full["records"] for m, sc in r["raw_scores"].items()
              if (r["model_id"], m) in need_all}
    addresses = yaml.safe_load((PINS / "addresses.yaml").read_text())
    config = {s["name"]: s for s in sources["sources"]}
    out = {"snapshot": snap, "restored_sha256": sha(dump(full)), "pinned_on": dt.date.today().isoformat(), "sources": {}}
    ok = True
    for name in sorted({e["source"] for e in need_all.values()}):
        need, src = {k: e for k, e in need_all.items() if e["source"] == name}, config[name]
        rows = matched[matched["source"] == src["id"]]
        names = []
        for model, metric in sorted(need):
            hit = rows[(rows["model_id"] == model) & (rows["metric"] == metric) & (rows["value"] == values[(model, metric)])]
            if hit.empty:
                raise SystemExit(f"{name}: no input row for {model} {metric}")
            names.append([model, metric, hit.iloc[0]["source_model"]])
        entry = {"name": name, "scores": len(need), "rows": names}
        at, truth = addresses[src["id"]], {k: values[k] for k in need}
        if len(need) >= MIN_DIGEST:
            entry["digest"] = digest(truth)
        if "model_cards" in at:
            revs = dict(zip(models["model_id"], models["sha"]))
            tries = [{"revisions": {m: revs[m] for m in sorted({m for m, _ in need})}}]
        else:
            ext = Path(urllib.parse.urlparse(at.get("path") or at["url"]).path).suffix or ".json"
            tries = [{"url": u, "save_as": src["id"] + ext} for u in pin_address(at, str(spec["build_date"]), Web({}))]
        good = False
        for t in tries:
            web = Web({**entry, **t})
            try:
                got = pick(read_source(src, web), names, need)
            except Exception as e:  # noqa: BLE001 - try the next copy
                got, web.note = {}, f"could not be read ({type(e).__name__})"
            good = got == truth
            same = sum(got.get(k) == v for k, v in truth.items())
            print(f"{'OK  ' if good else 'FAIL'} {name}: {same} of {len(need)} scores equal; {t.get('url', 'model cards')}"
                  + (f"; {web.note}" if web.note and not good else ""), flush=True)
            if not good:
                for k in [k for k in truth if got.get(k) != truth[k]][:12]:
                    print(f"       {'missing' if k not in got else 'differs'}: {k[0]} {k[1]}")
            if good or t is tries[-1]:
                entry.update(t, **({"sha256": web.seen} if web.seen else {}))
                if at.get("url") and t["url"] != at["url"]:      # an archived copy: its owner's own address is the second choice
                    entry["also"] = [at["url"]]
            if good:
                break
        ok &= good
        out["sources"][src["id"]] = entry
    out["complete"] = bool(ok)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("restore", help="fetch the left-out scores and rebuild the complete snapshot")
    r.add_argument("--public", type=Path, required=True, help="the released atlas-<snapshot>.json")
    r.add_argument("--out", type=Path, help="where to write the complete snapshot")
    r.add_argument("--check", action="store_true", help="report on each source and write nothing")
    r.add_argument("--allow-changed", action="store_true",
                   help="with --check: no error for a source that overwrites its file and has changed since the snapshot (OLD)")
    r.add_argument("--pins", type=Path, help="default: release/restore/<snapshot>.json")
    r.add_argument("--taxonomy", type=Path, help="default: taxonomy.yaml next to --public, else config/taxonomy.yaml")
    r.add_argument("--from-dir", type=Path)
    r.add_argument("--save-dir", type=Path)
    p = sub.add_parser("pin", help="record addresses and checksums for a new snapshot")
    p.add_argument("--snapshot", required=True)
    p.add_argument("--raw", type=Path, required=True)
    b = sub.add_parser("blank", help="make the released file from the repository's snapshot, to test with")
    b.add_argument("--snapshot", required=True)
    b.add_argument("--out", type=Path, required=True)
    b.add_argument("--code", type=Path, help="also write the pipeline archive's files here, to test with the snapshot's own code")
    a = ap.parse_args()
    sources = yaml.safe_load((ROOT / "config" / "sources.yaml").read_text())
    if a.cmd == "pin":
        pins = pin(a.snapshot, a.raw, sources)
        text = json.dumps(pins, ensure_ascii=False, indent=1)
        text = re.sub(r'\[\n\s+("(?:[^"\\]|\\.)*"),\n\s+("(?:[^"\\]|\\.)*"),\n\s+("(?:[^"\\]|\\.)*")\n\s+\]', r"[\1, \2, \3]", text)
        (PINS / f"{a.snapshot}.json").write_text(text + "\n")
        return 0 if pins["complete"] else 1
    if a.cmd == "blank":
        from tools.build_release import load_snapshot, snapshot_code
        from tools.redistribution import redact
        spec = yaml.safe_load((ROOT / "release" / "snapshots.yaml").read_text())[a.snapshot]
        public = redact(load_snapshot(ROOT / spec["file"]), sources)
        a.out.write_bytes(dump(public))
        for name, body in (snapshot_code(spec, sources, public) if a.code else {}).items():
            (a.code / name).parent.mkdir(parents=True, exist_ok=True)
            (a.code / name).write_bytes(body)
        return 0
    if not a.check and not a.out:
        ap.error("give --out, or --check")
    if a.allow_changed and not a.check:
        ap.error("--allow-changed goes with --check")
    public = json.loads(a.public.read_bytes())
    pins = json.loads((a.pins or PINS / f"{public['atlas_version']}.json").read_text())
    values, failed = collect(public, pins, sources, a.from_dir, a.save_dir)
    if failed:
        print(f"\nNothing written: {len(failed)} source(s) could not be read or have changed; see the lines marked FAIL or OLD.")
        return 0 if a.allow_changed and all(failed.values()) else 1
    beside = a.public.parent / "taxonomy.yaml"
    tax = a.taxonomy or (beside if beside.exists() else ROOT / "config" / "taxonomy.yaml")
    full = dump(fill(public, values, yaml.safe_load(tax.read_text())))
    if sha(full) != pins["restored_sha256"]:
        print(f"\nNothing written: the restored file has SHA-256 {sha(full)}, expected {pins['restored_sha256']}.")
        return 1
    print(f"\nThe restored snapshot has the cited SHA-256 {pins['restored_sha256']}.")
    if a.out:
        a.out.write_bytes(full)
        print(f"Written to {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
