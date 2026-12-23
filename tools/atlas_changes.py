"""What changed between atlas builds: the ledger behind the What's new page and its RSS feed.

    # after a rebuild: compare it with the last recorded build and add one ledger entry
    python tools/atlas_changes.py record --atlas site/data/atlas.json --kind live
    # when the site is built: weekly summaries and the feed
    python tools/atlas_changes.py render --atlas site/data/atlas.json --out _site/data/changes \
        --feed _site/feed.xml --config _site/config.js
    # once, to start the ledger from git history (needs an unshallow clone)
    python tools/atlas_changes.py backfill --since <commit>

Ledger (data/changes/):
  state.json          compact copy of the last recorded build (models, licenses, top picks)
  builds/<stamp>.json one entry per build: its difference from the build recorded before it

Every entry is a difference against state.json, not against "yesterday", so a build that reached
main by hand is never lost: the next `record` (or `render`, which adds a pending entry to its
output without writing the ledger) picks it up.

Kinds: live = daily update, full = weekly rebuild, fix = any other rebuild (a correction to the
atlas's own data or pipeline). Nothing is estimated here; scores keep their evidence level.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import re
import subprocess
from concurrent.futures import ProcessPoolExecutor
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "data" / "changes"
INVENTORY = "docs/project-knowledge/20_model_inventory.csv"
FRESH_DAYS = 60    # "newly released" = published on the Hub at most this long before the atlas added it
HIGHLIGHTS = 6
KINDS = ("live", "full", "fix")
TOP_N = 3
# A week's feed item is written once, a day after the week ends, so a weekly rebuild that is
# merged late on Sunday is still in it. Feed readers do not show later edits of an item.
FEED_GRACE = timedelta(hours=24)
FEED_ITEMS = 26
# Kept in the counts and the full list, but not put forward as highlights or in the feed.
NOT_HIGHLIGHTED = re.compile(r"nsfw|porn|hentai|uncensored|abliterat|heretic", re.I)


def dumps(x) -> str:
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


# ---------- one build -> compact state ----------
def extract(atlas: dict) -> dict:
    """The parts of a build that the page reports on.

    Top picks follow the site's own order (drawShortlist in site/app.js, default filters): models
    that fit the device, best score first, then fastest. Models without a score are left out: a
    change among them is a change in speed order, not a better model.
    """
    by_model: dict[str, list] = {}
    for r in atlas["records"]:
        by_model.setdefault(r["model_id"], []).append(r)
    models, tiers_of = {}, {}
    for mid, recs in by_model.items():
        r = next((x for x in recs if x.get("quant_method") == "none"), None) \
            or next((x for x in recs if x.get("quant_method") != "torch_dynamic"), recs[0])
        measured = any(s.get("evidence_level") == "MEASURED" for x in recs for s in (x.get("speed") or {}).values())
        models[mid] = {"role": r.get("role"), "task": r.get("sub_area"), "params": r.get("params_total"),
                       "released": r.get("release_date"), "tier": r.get("license_tier"),
                       "license": r.get("license_id"), "speed_measured": measured}
        tiers_of[mid] = r.get("license_tier") or "E"
    slots: dict[str, dict[str, list]] = {}
    for c in atlas["cells"]:
        if c.get("feasibility") == "no" or not c.get("best_variant_id") or c.get("norm_score") is None:
            continue
        if models.get(c["model_id"], {}).get("role") != "edge":
            continue
        slots.setdefault(c["sub_area"], {}).setdefault(c["compute_tier"], []).append(c)
    picks, picks_ab = {}, {}
    for task, devs in slots.items():
        for dev, cells in devs.items():
            cells.sort(key=lambda c: (-c["norm_score"], -((c.get("speed") or {}).get("value") or -1)))
            row = [[c["model_id"], round(c["norm_score"], 1), c.get("evidence_level")] for c in cells]
            picks.setdefault(task, {})[dev] = row[:TOP_N]
            ab = [x for x in row if tiers_of[x[0]] in "AB"]
            if ab:
                picks_ab.setdefault(task, {})[dev] = ab[0]
    refs = {r["sub_area"]: r["model_id"] for r in atlas.get("references", [])
            if r.get("frontier") == "overall" and r.get("reference_scope") != "measured_edge"}
    return {"generated_at": atlas["generated_at"], "models": models, "picks": picks,
            "picks_commercial": picks_ab, "references": refs}


def watch_likes(watch: dict) -> dict[str, int]:
    """Likes of the models a daily run admitted (watch.json); the inventory lists them only after a weekly rebuild."""
    return {r["model_id"]: int(r.get("likes") or 0) for r in watch.get("admitted", [])}


def read_likes(text: str) -> dict[str, int]:
    """Hugging Face likes per model (only used to order the lists of new models)."""
    return {r["model_id"]: int(float(r.get("likes") or 0)) for r in csv.DictReader(io.StringIO(text))}


# ---------- two states -> one entry ----------
def diff(old: dict, new: dict, kind: str, when: str, likes: dict[str, int] | None = None) -> dict:
    om, nm = old["models"], new["models"]
    e = {"date": when, "kind": kind, "from": old["generated_at"], "to": new["generated_at"],
         "added": {m: {**nm[m], "likes": (likes or {}).get(m, 0)} for m in sorted(set(nm) - set(om))},
         "removed": {m: om[m] for m in sorted(set(om) - set(nm))},
         "licenses": {m: {"before": [om[m]["tier"], om[m]["license"]], "after": [nm[m]["tier"], nm[m]["license"]]}
                      for m in sorted(set(om) & set(nm))
                      if (om[m]["tier"], om[m]["license"]) != (nm[m]["tier"], nm[m]["license"])},
         "newly_measured": sorted(m for m in nm if nm[m]["speed_measured"] and not om.get(m, {}).get("speed_measured")),
         "totals": {"edge": sum(v["role"] == "edge" for v in nm.values()),
                    "reference": sum(v["role"] == "reference" for v in nm.values())},
         "picks": [], "picks_commercial": [], "references": []}
    for task in sorted(set(old["picks"]) | set(new["picks"])):
        a, b = old["picks"].get(task, {}), new["picks"].get(task, {})
        for dev in sorted(set(a) | set(b)):
            x, y = a.get(dev) or [], b.get(dev) or []
            if [p[0] for p in x] != [p[0] for p in y]:
                e["picks"].append({"task": task, "device": dev, "before": x, "after": y})
    a, b = old["picks_commercial"], new["picks_commercial"]
    for task in sorted(set(a) | set(b)):
        for dev in sorted(set(a.get(task, {})) | set(b.get(task, {}))):
            x, y = a.get(task, {}).get(dev), b.get(task, {}).get(dev)
            if (x and x[0]) != (y and y[0]):
                e["picks_commercial"].append({"task": task, "device": dev, "before": x, "after": y})
    for task in sorted(set(old["references"]) | set(new["references"])):
        x, y = old["references"].get(task), new["references"].get(task)
        if x != y:
            e["references"].append({"task": task, "before": x, "after": y})
    return e


def stamp(iso: str) -> str:
    return re.sub(r"[^0-9TZ]", "", iso)


def load_entries(ledger: Path = LEDGER) -> list[dict]:
    out = [json.loads(p.read_text()) for p in sorted((ledger / "builds").glob("*.json"))]
    return sorted(out, key=lambda e: (e["date"], e["to"]))


def record(new: dict, kind: str, when: str | None = None, likes: dict | None = None,
           ledger: Path = LEDGER) -> dict | None:
    """Add the entry for this build. The first call only stores the state (nothing to compare with)."""
    sp = ledger / "state.json"
    old = json.loads(sp.read_text()) if sp.exists() else None
    if old and new["generated_at"] <= old["generated_at"]:
        return None  # already recorded, or older than the last recorded build
    (ledger / "builds").mkdir(parents=True, exist_ok=True)
    entry = None
    if old:
        entry = diff(old, new, kind, when or new["generated_at"], likes)
        (ledger / "builds" / f"{stamp(new['generated_at'])}.json").write_text(dumps(entry) + "\n")
    # one model per line keeps the daily git diff of this file small
    lines = ",\n".join(f"{json.dumps(m, ensure_ascii=False)}:{dumps(v)}" for m, v in sorted(new["models"].items()))
    rest = {k: v for k, v in new.items() if k != "models"}
    sp.write_text(dumps(rest)[:-1] + ',"models":{\n' + lines + "\n}}\n")
    return entry


# ---------- entries -> weeks ----------
def week_start(iso: str) -> date:
    d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone.utc).date()
    return d - timedelta(days=d.weekday())


def _net_licenses(entries: list[dict]) -> dict:
    net: dict[str, dict] = {}
    for e in entries:
        for m, c in e["licenses"].items():
            cur = net.setdefault(m, {"before": c["before"], "kinds": []})
            cur["after"] = c["after"]
            cur["kinds"].append(e["kind"])
    return {m: c for m, c in net.items() if c["before"] != c["after"]}


def _net_slots(entries: list[dict], key: str) -> dict:
    """(task, device) -> first state and last state of the week, with the kinds of build that moved it."""
    net: dict[tuple, dict] = {}
    for e in entries:
        for c in e[key]:
            cur = net.setdefault((c["task"], c.get("device")), {"before": c["before"], "kinds": []})
            cur["after"] = c["after"]
            cur["kinds"].append(e["kind"])
    return net


def _group(changes: list[dict], proxies: dict[str, str]) -> list[dict]:
    """Same task, same new and old model: one row with the list of devices. A task that borrows
    another task's scores (taxonomy proxy_of) is folded into that task's row when it says the same."""
    rows: dict[tuple, dict] = {}
    for c in changes:
        b, a = c["before"], c["after"]
        k = (c["task"], a and a[0], b and b[0], c["why"])
        row = rows.setdefault(k, {"task": c["task"], "now": a, "before": b, "why": c["why"], "devices": []})
        row["devices"].append(c["device"])
        if a and a[1] > row["now"][1]:
            row["now"] = a
        if b and row["before"] and b[1] > row["before"][1]:
            row["before"] = b
    for (task, *rest), row in list(rows.items()):
        src = rows.get((proxies.get(task), *rest))
        if src and src["devices"] == row["devices"]:
            src.setdefault("also", []).append(task)
            del rows[(task, *rest)]
    return sorted(rows.values(), key=lambda r: (r["why"] != "new", r["now"] is None, -len(r["devices"]), r["task"]))


def summarize_week(entries: list[dict], proxies: dict[str, str]) -> dict:
    """Net change over a week: something that moved and moved back is not listed."""
    added, removed, measured = {}, {}, set()
    for e in entries:
        for m, v in e["added"].items():
            if m in removed:
                del removed[m]
            else:
                added[m] = {**v, "on": e["date"][:10]}
        for m, v in e["removed"].items():
            if m in added:
                del added[m]
            else:
                removed[m] = {**v, "kind": e["kind"]}
        measured |= set(e["newly_measured"])

    def why(before, after, kinds) -> str:
        if after and after[0] in added:
            return "new"          # the new pick joined the atlas this week
        if not before:
            return "first"        # nothing with a score fitted this device before
        if before[0] in removed:
            return "gone"         # the old pick left the atlas
        return "fix" if set(kinds) == {"fix"} else "rescored"

    first = []
    best_rank: dict[str, int] = {}
    for (task, dev), c in _net_slots(entries, "picks").items():
        b, a = (c["before"] or [None])[0], (c["after"] or [None])[0]
        if (b and b[0]) != (a and a[0]):
            first.append({"task": task, "device": dev, "before": b, "after": a, "why": why(b, a, c["kinds"])})
        had = {p[0] for p in c["before"]}
        for i, p in enumerate(c["after"]):
            if p[0] not in had and p[0] in added:
                best_rank[p[0]] = min(best_rank.get(p[0], 9), i + 1)
    com = []
    for (task, dev), c in _net_slots(entries, "picks_commercial").items():
        b, a = c["before"], c["after"]
        if (b and b[0]) != (a and a[0]):
            com.append({"task": task, "device": dev, "before": b, "after": a, "why": why(b, a, c["kinds"])})
    top = {(c["task"], c["device"]): c["after"] and c["after"][0] for c in first}
    com = [c for c in com if top.get((c["task"], c["device"])) != (c["after"] and c["after"][0])]  # already listed above
    refs = [{"task": t, "before": c["before"], "after": c["after"]}
            for (t, _), c in _net_slots(entries, "references").items()
            if c["before"] and c["after"] and c["before"] != c["after"] and t not in proxies]

    def model_row(m, v):
        fresh = bool(v["released"]) and v["released"] >= str(date.fromisoformat(v["on"]) - timedelta(days=FRESH_DAYS))
        return {"id": m, "task": v["task"], "params": v["params"], "released": v["released"], "tier": v["tier"],
                "fresh": fresh, "likes": v.get("likes", 0),
                **({"top": best_rank[m]} if m in best_rank else {}),
                **({"quiet": True} if NOT_HIGHLIGHTED.search(m) else {})}

    # Models that made a top 3 first, then new releases, then by likes on Hugging Face.
    def order(r):
        return (r.get("top", 9), r.get("quiet", False), not r["fresh"], -r["likes"], r["id"].lower())
    rows = {role: sorted((model_row(m, v) for m, v in added.items() if v["role"] == role), key=order)
            for role in ("edge", "reference")}
    lic = [{"id": m, **c, "kinds": sorted(set(c["kinds"]))} for m, c in sorted(_net_licenses(entries).items())]
    # A changed license class matters more to a reader than a renamed license of the same class.
    lic.sort(key=lambda c: (c["before"][0] == c["after"][0], c["id"].lower()))
    return {"builds": [{"date": e["date"], "kind": e["kind"]} for e in entries],
            "totals": entries[-1]["totals"],
            "added": rows["edge"], "added_reference": rows["reference"],
            "removed": [{"id": m, "task": v["task"], "role": v["role"]} for m, v in sorted(removed.items())],
            "removed_by_fix": sum(v["kind"] == "fix" for v in removed.values()),
            "picks": _group(first, proxies), "picks_commercial": _group(com, proxies), "references": refs,
            "licenses": lic, "newly_measured": len(measured - set(removed))}


def weeks(entries: list[dict], proxies: dict[str, str] | None = None) -> list[dict]:
    by: dict[date, list] = {}
    for e in entries:
        by.setdefault(week_start(e["date"]), []).append(e)
    return [{"start": str(s), "end": str(s + timedelta(days=6)), **summarize_week(es, proxies or {})}
            for s, es in sorted(by.items(), reverse=True)]


LONG_LISTS = ("added", "added_reference", "removed", "licenses")


def headline(w: dict) -> dict:
    """The part of a week every visitor downloads; the long lists stay in the week's own file."""
    out = {k: v for k, v in w.items() if k not in LONG_LISTS}
    out["counts"] = {k: len(w[k]) for k in LONG_LISTS}
    out["counts"]["added_fresh"] = sum(r["fresh"] for r in w["added"])
    out["counts"]["license_class"] = sum(c["before"][0] != c["after"][0] for c in w["licenses"])
    out["counts"]["license_by_fix"] = sum(c["kinds"] == ["fix"] for c in w["licenses"])
    out["highlights"] = [r for r in w["added"] if not r.get("quiet")][:HIGHLIGHTS]
    return out


# ---------- RSS ----------
def plural(n: int, one: str, many: str | None = None) -> str:
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def short(mid: str) -> str:
    return mid.split("/")[-1]


def feed_xml(ws: list[dict], names: dict, site: str, now: datetime) -> str:
    items = []
    for w in ws:
        closes = datetime.fromisoformat(w["end"]).replace(tzinfo=timezone.utc) + timedelta(days=1) + FEED_GRACE
        if now < closes or len(items) >= FEED_ITEMS:
            continue
        link = f"{site}whats-new.html#week-{w['start']}"
        picks = [p for p in w["picks"] if p["now"]]
        n_tasks = plural(len({p["task"] for p in picks}), "task")
        fresh = sum(r["fresh"] for r in w["added"])
        body = [f"<p>{plural(len(w['added']), 'small model')} joined the atlas ({fresh:,} newly released), plus "
                f"{plural(len(w['added_reference']), 'larger model')} kept for comparison. "
                f"The best pick changed in {n_tasks} on at least one device.</p>"]
        shown = [p for p in picks if not NOT_HIGHLIGHTED.search(p["now"][0])]
        shown = [p for i, p in enumerate(shown) if p["task"] not in {q["task"] for q in shown[:i]}]  # one per task
        if sum(p["why"] == "fix" for p in picks) > len(picks) / 2:
            body.append("<p>Most best picks changed because the atlas corrected its own data, not because a new model came out.</p>")
        if shown:
            body.append("<p>New best picks:</p><ul>" + "".join(
                f"<li>{escape(names['tasks'].get(p['task'], p['task']))}: {escape(short(p['now'][0]))} "
                f"({plural(len(p['devices']), 'device type')})</li>" for p in shown) + "</ul>")
        changed = [c for c in w["licenses"] if c["before"][0] != c["after"][0]]
        ours = sum(c["kinds"] == ["fix"] for c in changed)
        if changed:
            body.append(f"<p>The license type changed for {plural(len(changed), 'model')}"
                        + (f", {ours:,} of them because the atlas corrected its own records" if ours else "") + ".</p>")
        body.append(f'<p><a href="{escape(link)}">See the full list</a></p>')
        d = datetime.fromisoformat(w["end"])
        title = f"Week to {d.day} {d:%B %Y}: {plural(len(w['added']), 'small model')} added, best pick changed in {n_tasks}"
        items.append(f"<item><title>{escape(title)}</title><link>{escape(link)}</link>"
                     f'<guid isPermaLink="false">atlas-week-{w["start"]}</guid>'
                     f"<pubDate>{format_datetime(closes)}</pubDate><description>{escape(''.join(body))}</description></item>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>Open-Weight Model Atlas: what's new</title><link>{escape(site)}whats-new.html</link>"
            "<description>Once a week: new small AI models that run on your own device, new best picks and license changes.</description>"
            f'<language>en</language><lastBuildDate>{format_datetime(now)}</lastBuildDate>'
            f'<atom:link href="{escape(site)}feed.xml" rel="self" type="application/rss+xml"/>\n'
            + "\n".join(items) + "\n</channel></rss>\n")


def plain_names(path: Path = ROOT / "site" / "labels.js") -> dict[str, dict]:
    """The site's plain-language task and device names (site/labels.js), so page, feed and site agree."""
    text = path.read_text() if path.exists() else ""

    def block(name: str) -> str:
        m = re.search(rf"const {name} = {{(.*?)\n  }};", text, re.S)
        return m.group(1) if m else ""
    return {"tasks": dict(re.findall(r'"([\w.]+)": "([^"]+)"', block("TASKS"))),
            "devices": dict(re.findall(r'(\w+): {{ name: "([^"]+)"'.replace("{{", "{"), block("DEVICES")))}


def mentioned(ws: list[dict]) -> set[str]:
    """Every model the page links to; those no longer in the atlas have no page of their own."""
    ids = set()
    for w in ws:
        ids |= {r["id"] for k in LONG_LISTS for r in w[k]}
        ids |= {x[0] for k in ("picks", "picks_commercial") for p in w[k] for x in (p["now"], p["before"]) if x}
        ids |= {m for r in w["references"] for m in (r["before"], r["after"])}
    return ids


def render(atlas: dict, meta: dict, now: datetime, ledger: Path = LEDGER, site: str = "") -> tuple[dict, str | None]:
    entries = load_entries(ledger)
    proxies = {s["id"]: s["proxy_of"] for a in meta["areas"] for s in a["sub_areas"] if s.get("proxy_of")}
    state = json.loads((ledger / "state.json").read_text())
    new = extract(atlas)
    if new["generated_at"] > state["generated_at"]:  # a build that nobody recorded yet
        entries.append(diff(state, new, "fix", new["generated_at"]))
    names = {"tasks": {s["id"]: s["name"] for a in meta["areas"] for s in a["sub_areas"]},
             "devices": {t["id"]: t["name"] for t in meta["tiers"]}}
    plain = plain_names()
    for k in names:
        names[k].update({i: v for i, v in plain[k].items() if i in names[k]})
    ws = weeks(entries, proxies)
    data = {"built": new["generated_at"], "since": min((e["from"] for e in entries), default=new["generated_at"]),
            "missing": sorted(mentioned(ws) - set(new["models"])), "names": names, "feed": bool(site), "weeks": ws, "fresh_days": FRESH_DAYS}
    return data, feed_xml(ws, names, site, now) if site else None


# ---------- command line ----------
def _show(ref: str, path: str) -> str:
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def _state_at(sha: str) -> dict:
    """The atlas of one commit: compressed since 2026-12, the plain file before that."""
    got = subprocess.run(["git", "show", f"{sha}:site/data/atlas.json.gz"], cwd=ROOT, capture_output=True)
    return extract(json.loads(gzip.decompress(got.stdout) if got.returncode == 0 else _show(sha, "site/data/atlas.json")))


def backfill(since: str, jobs: int = 3) -> None:
    log = subprocess.run(["git", "log", "--reverse", "--format=%H%x09%cI%x09%s", f"{since}..HEAD", "--", "site/data/atlas.json", "site/data/atlas.json.gz"],
                         cwd=ROOT, check=True, capture_output=True, text=True).stdout.splitlines()
    commits = [line.split("\t", 2) for line in log]
    with ProcessPoolExecutor(jobs) as pool:
        states = pool.map(_state_at, [since] + [c[0] for c in commits])
        record(next(states), "fix")
        for (sha, when, subject), state in zip(commits, states):
            kind = "live" if "Live atlas update" in subject else "full" if "atlas refresh" in subject else "fix"
            when = datetime.fromisoformat(when).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            e = record(state, kind, when, read_likes(_show(sha, INVENTORY)))
            print(sha[:7], kind, when, "skipped" if e is None else line_summary(e), "|", subject[:60])


def line_summary(e: dict) -> str:
    return (f"+{len(e['added'])} -{len(e['removed'])} models, {len(e['picks'])} top-{TOP_N} lists, "
            f"{len(e['references'])} references, {len(e['licenses'])} licenses")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("record")
    p.add_argument("--atlas", required=True)
    p.add_argument("--kind", required=True, choices=KINDS)
    p.add_argument("--watch", default="", help="watch.json of a daily run (likes of the new models)")
    p = sub.add_parser("render")
    p.add_argument("--atlas", default="site/data/atlas.json")
    p.add_argument("--meta", default="site/data/meta.json")
    p.add_argument("--out", required=True, help="folder for index.json and one file per week")
    p.add_argument("--feed", default="")
    p.add_argument("--config", default="", help="config.js with siteUrl; without a siteUrl no feed is written")
    p = sub.add_parser("backfill")
    p.add_argument("--since", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "record":
        likes = read_likes((ROOT / INVENTORY).read_text())
        if a.watch and Path(a.watch).exists():
            likes.update(watch_likes(json.loads(Path(a.watch).read_text())))
        e = record(extract(json.loads(Path(a.atlas).read_text())), a.kind, likes=likes)
        print("nothing to record" if e is None else line_summary(e))
    elif a.cmd == "backfill":
        backfill(a.since)
    else:
        site = ""
        if a.config:
            m = re.search(r'^\s*siteUrl:\s*"([^"]*)"', Path(a.config).read_text(), re.M)
            site = m.group(1) if m else ""
        data, feed = render(json.loads(Path(a.atlas).read_text()), json.loads(Path(a.meta).read_text()),
                            datetime.now(timezone.utc), site=site)
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        for w in data["weeks"]:
            (out / f"week-{w['start']}.json").write_text(dumps({k: w[k] for k in LONG_LISTS}))
        (out / "index.json").write_text(dumps({**data, "weeks": [headline(w) for w in data["weeks"]]}))
        if feed and a.feed:
            Path(a.feed).write_text(feed)
        print(f"what's new: {len(data['weeks'])} weeks, feed {'written' if feed and a.feed else 'not written (no siteUrl)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
