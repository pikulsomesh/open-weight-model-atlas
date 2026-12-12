"""Pre-submission text checks: every \\AV key is defined, and no rendered range has equal ends.

Usage: python3 paper/check_text.py [paper/main_submission.pdf]   (exit 1 on any problem)
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def defined_keys():
    txt = (ROOT / "generated" / "numbers.tex").read_text()
    return set(re.findall(r"\\AtlasSet\{([^}]*)\}", txt))


def used_keys():
    used = {}
    for p in [ROOT / "main.tex", *sorted((ROOT / "sections").glob("*.tex")), *sorted((ROOT / "generated").glob("*.tex"))]:
        for k in re.findall(r"\\AV\{([^}]*)\}", p.read_text()):
            used.setdefault(k, p.name)
    return used


def main():
    bad = 0
    keys = defined_keys()
    for k, f in sorted(used_keys().items()):
        if k and k != "key" and k not in keys:
            print(f"undefined \\AV key: {k} ({f})")
            bad += 1
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "main_submission.pdf"
    if pdf.exists():
        text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
        for m in re.finditer(r"(?<![\d.])(\d+(?:\.\d+)?)\s?%?\s?(?:to|–|-|--)\s?\1\s?%", text):
            print(f"range with equal ends: '{m.group(0)}'")
            bad += 1
        for m in re.finditer(r"AUTHOR-[A-Z]+|\bREMAIN\b|\[not yet released\]|\bTODO\b|\bXXX\b", text):
            print(f"author marker left in PDF: '{m.group(0)}'")   # placeholders must never reach a submission
            bad += 1
        for m in re.finditer(r"\[(?:x|fig1|res|edge|gap|tiers)\.[\w.]+\]", text):
            print(f"unresolved macro in PDF: {m.group(0)}")
            bad += 1
    print("text checks:", "OK" if not bad else f"{bad} problem(s)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
