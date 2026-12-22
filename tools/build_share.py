"""Pages and tags that help people find the atlas from a search engine or a shared link.

Two steps on the built site:

1. (tools/build_site.sh) tasks/<task>.html: one plain page per task ("Small open models for speech to text"), with the
   best scored models for common devices. Written as HTML, so it can be read without JavaScript.
   Picks come from data/kits.json (tools/build_kits.py), the same list as "What your device can run".
2. (--tags; .github/workflows/pages.yml, after the identity check) A canonical link and link-preview tags in every page, structured data on the home page, and
   sitemap.xml. These hold the site's address (siteUrl in config.js), so the anonymous copy
   never gets them.

    python tools/build_share.py _site
    python tools/build_share.py _site --tags
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
NAME = "Open-Weight Model Atlas"
IMAGE = "share.png"
IMAGE_ALT = "Open-Weight Model Atlas: find a small AI model that runs on your own device"
# Devices shown on a task page, in this order. The finder has the rest.
DEVICES = ["cpu_4c_16g", "cpu_4c_8g", "apple_16g", "phone_8g", "sbc_8g"]
EVIDENCE = {"MEASURED": "tested by us", "PUBLISHED": "published result", "PREDICTED": "estimated by us"}
# One model per address (model.html?id=...), so a fixed canonical link would merge them all.
NO_CANONICAL = {"model.html"}


def js_map(text: str, name: str) -> dict[str, str]:
    """Read `const NAME = { "id": "words", ... }` from site/labels.js."""
    m = re.search(rf"const {name} = \{{(.*?)\n  \}};", text, re.S)
    return dict(re.findall(r'"([\w.]+)":\s*"([^"]+)"', m.group(1))) if m else {}


def js_devices(text: str) -> dict[str, dict]:
    return {i: {"name": n, "on": o} for i, n, o in re.findall(r'(\w+): \{ name: "([^"]+)", on: "([^"]+)" \}', text)}


def site_url(config: Path) -> str:
    m = re.search(r'^\s*siteUrl:\s*"([^"]*)"', config.read_text(), re.M) if config.is_file() else None
    return m.group(1).rstrip("/") + "/" if m and m.group(1) else ""


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def lower_first(s: str) -> str:
    return s[:1].lower() + s[1:]


def gb(x: float | None) -> str:
    return "unknown" if x is None else f"{round(x * 1024)} MB" if x < 1 else f"{x:.1f} GB"


def params(p: float | None) -> str:
    return "" if not p else f"{p:.1f} billion parameters" if p >= 1 else f"{round(p * 1000)} million parameters"


def shell(title: str, desc: str, body: str, snapshot: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <script src="../theme.js"></script>
  <script src="../counter.js" defer></script>
  <link rel="stylesheet" href="../styles.css">
  <link rel="stylesheet" href="../atlas.css">
  <link rel="stylesheet" href="../kit.css">
  <link rel="stylesheet" href="../mobile.css">
</head>
<body>
  <header class="top">
    <a href="../index.html" class="brand">{NAME}</a>
    <nav><a href="../index.html">Find a model</a> <a href="../guide.html">How to pick</a> <a href="../demo/">Try it live</a> <a href="../whats-new.html">What's new</a> <a href="../about.html">Research</a></nav>
  </header>
  <main class="prose wide">
{body}
  </main>
  <footer id="footer">
    Data from {escape(snapshot)}. License information is guidance, not legal advice; read the license itself before you rely on it.
    Data: CC BY 4.0, except benchmark scores from others, which keep their sources' terms.
    <span class="ai-note">Built with AI assistance (code, data analysis and drafting); every part was reviewed and approved by the author.</span>
  </footer>
</body>
</html>
"""


def task_page(t: dict, kits: dict, devices: dict, snapshot: str, commercial: str) -> str | None:
    """HTML for one task, or None when no listed device has a scored model that fits."""
    of = "the best small model we tested" if t["scope"] == "measured_edge" else "the best open model"
    blocks, first = [], None
    for d in DEVICES:
        picks = (kits.get(f"{d}|commercial") or {}).get("routes", {}).get(t["id"])
        if not picks or d not in devices:
            continue
        rows = []
        for p in picks:
            link = f"../model.html?id={quote(p['m'], safe='/')}&amp;hw={d}&amp;task={t['id']}"
            org, short = p["m"].split("/", 1)
            meta = " · ".join(x for x in (org, params(p["p"])) if x)
            width = max(0, min(100, p["s"]))
            rows.append(f'<tr><td><a href="{link}">{escape(short)}</a><div class="small muted">{escape(meta)}</div></td>'
                        f'<td><span class="scorebar" aria-hidden="true"><span style="width:{width}%"></span></span>{round(p["s"])}%'
                        f'<div class="small muted">{EVIDENCE.get(p["ev"], "estimated by us")}</div></td>'
                        f'<td>{gb(p["mem"])}</td></tr>')
        extra = (kits.get(f"{d}|any") or {}).get("routes", {}).get(t["id"]) or []
        note = ""
        if extra and extra[0]["m"] != picks[0]["m"] and extra[0]["s"] > picks[0]["s"]:
            note = (f'<p class="small">With no limit on the license, <strong>{escape(extra[0]["m"].split("/", 1)[1])}</strong> '
                    f'scores higher ({round(extra[0]["s"])}%). Read its license before using it at work.</p>')
        if first is None:
            first = (picks[0], d)
        blocks.append(f"""    <h2>On {escape(devices[d]['on'])}</h2>
    <div class="table-wrap"><table>
      <thead><tr><th scope="col">Model</th><th scope="col">Quality, compared with {of}</th><th scope="col">Memory needed</th></tr></thead>
      <tbody>{''.join(rows)}</tbody></table></div>
    {note}
    <p class="small"><a href="../index.html#task={t['id']}&amp;hw={d}">See every model for this device</a></p>""")
    if not blocks:
        return None
    few = (f"{t['scored']:,} of the {t['listed']:,} small models listed for this task have a score, "
           "so a good model without one is missing from these tables.") if t.get("listed") else ""
    p, d = first
    low = t["low"]
    desc = (f"Small open AI models for {low} that run on your own computer or phone. "
            f"Top pick for {devices[d]['on']}: {p['m'].split('/', 1)[1]}. Quality, memory and license compared.")
    body = f"""    <!-- AUTHOR-REWRITE: headline and intro are a draft; rework in your own words. -->
    <p class="small"><a href="./">‹ All tasks</a></p>
    <h1>Small open models for {escape(low)}</h1>
    <p class="lede">These models are free to download and run on your own device. Each table lists up to three
      with the highest scores among those that fit and that allow commercial use, some with conditions ({commercial}).</p>
{chr(10).join(blocks)}
    <h2>How to read this</h2>
    <p>Quality compares a model with {of} for this task, which counts as 100%. "Tested by us" means we ran the test ourselves,
      "published result" means it comes from a paper, model card or leaderboard, and "estimated by us" means we worked it out from other results. {few}</p>
    <p>New to this? <a href="../guide.html">How to pick a model</a> explains it in two minutes.</p>"""
    return shell(f"Small open models for {low} · {NAME}", desc, body, snapshot)


def task_pages(out: Path) -> list[str]:
    data = out / "data"
    if not (data / "kits.json").is_file() or not (data / "meta.json").is_file():
        return []
    kits, meta = (json.loads((data / f).read_text()) for f in ("kits.json", "meta.json"))
    labels = (out / "labels.js").read_text() if (out / "labels.js").is_file() else ""
    names, areas = js_map(labels, "TASKS"), js_map(labels, "AREAS")
    areas |= dict(re.findall(r'(\w+): "([^"]+)"', (re.search(r"const AREAS = \{(.*?)\};", labels, re.S) or [""])[0]))
    devices = {t["id"]: {"name": t["name"], "on": t["name"]} for t in meta["tiers"]} | js_devices(labels)
    index = data / "atlas/index.json"
    refs = json.loads(index.read_text()).get("references", []) if index.is_file() else []
    scope = {r["sub_area"]: r.get("reference_scope") for r in refs if r.get("frontier", "overall") == "overall"}
    counts_p = data / "counts.json"
    counts = {c["id"]: c for c in json.loads(counts_p.read_text()).get("tasks", [])} if counts_p.is_file() else {}
    snapshot = kits.get("atlas_snapshot") or str(date.today())
    dest = out / "tasks"
    dest.mkdir(exist_ok=True)
    made, sections = [], []
    for a in meta["areas"]:
        items = []
        for s in a["sub_areas"]:
            name = names.get(s["id"], s["name"])
            c = counts.get(s["id"], {})
            t = {"id": s["id"], "low": lower_first(name), "scope": scope.get(s["id"]),
                 "scored": c.get("scored", 0), "listed": c.get("small_models")}
            html = task_page(t, kits["kits"], devices, snapshot, "license tier A or B")
            if html is None:
                continue
            fn = f"{slug(name)}.html"
            (dest / fn).write_text(html)
            made.append(f"tasks/{fn}")
            items.append(f'<li><a href="{fn}">{escape(name)}</a></li>')
        if items:
            sections.append(f"    <h2>{escape(areas.get(a['id'], a['name']))}</h2>\n    <ul>{''.join(items)}</ul>")
    body = f"""    <!-- AUTHOR-REWRITE: headline and intro are a draft; rework in your own words. -->
    <h1>Small open models by task</h1>
    <p class="lede">Pick what you want to do. Each page lists the best scored models that fit a laptop, a Mac, a phone or a Raspberry Pi.</p>
{chr(10).join(sections)}
    <p>To set your exact device, license and model size, use <a href="../index.html">Find a model</a>.</p>"""
    (dest / "index.html").write_text(shell(
        f"Small open models by task · {NAME}",
        "Free AI models you can run yourself, by task: chat, coding, speech to text, reading text aloud, images, video and search.",
        body, snapshot))
    return ["tasks/index.html", *made]


def head_tags(html: str, url: str, base: str, canonical: bool) -> str:
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)">', html, re.S)
    title = title.group(1).strip() if title else NAME
    tags = []
    if canonical:
        tags += [f'<link rel="canonical" href="{url}">', f'<meta property="og:url" content="{url}">']
    tags += ['<meta property="og:type" content="website">', f'<meta property="og:site_name" content="{NAME}">',
             f'<meta property="og:title" content="{title.replace(chr(34), "&quot;")}">']
    if desc:
        tags.append(f'<meta property="og:description" content="{desc.group(1)}">')
    tags += [f'<meta property="og:image" content="{base}{IMAGE}">', '<meta property="og:image:width" content="1200">',
             '<meta property="og:image:height" content="630">', f'<meta property="og:image:alt" content="{IMAGE_ALT}">',
             '<meta name="twitter:card" content="summary_large_image">']
    return "".join(f"  {t}\n" for t in tags)


def add_tags(out: Path, base: str) -> list[str]:
    """Tag every page once; return the addresses for the sitemap."""
    urls = []
    for p in sorted(out.rglob("*.html")):
        rel = p.relative_to(out).as_posix()
        html = p.read_text()
        if "</head>" not in html or 'property="og:title"' in html:
            continue
        url = base + re.sub(r"(^|/)index\.html$", r"\1", rel)
        canonical = rel not in NO_CANONICAL and 'rel="canonical"' not in html
        tags = head_tags(html, url, base, canonical)
        if rel == "index.html":
            ld = {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": base,
                  "description": "Find a small open-weight AI model that runs on your own device."}
            tags += f'  <script type="application/ld+json">{json.dumps(ld)}</script>\n'
        p.write_text(html.replace("</head>", tags + "</head>", 1))
        if rel not in NO_CANONICAL and 'name="robots" content="noindex' not in html:
            urls.append(url)
    return urls


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", type=Path)
    ap.add_argument("--tags", action="store_true", help="add the link tags and sitemap.xml instead of the task pages")
    a = ap.parse_args()
    if not a.tags:
        print(f"share: {len(task_pages(a.out))} task pages")
        return
    base = site_url(a.out / "config.js")
    if not base:
        raise SystemExit("share: no siteUrl in config.js, so there is no address to put in the tags")
    urls = add_tags(a.out, base)
    body = "".join(f"  <url><loc>{escape(u)}</loc></url>\n" for u in urls)
    (a.out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                       f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')
    print(f"share: {len(urls)} pages in sitemap.xml")


if __name__ == "__main__":
    main()
