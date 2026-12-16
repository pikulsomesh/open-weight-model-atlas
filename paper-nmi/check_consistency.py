#!/usr/bin/env python3
"""Consistency check of the NMI main text and Supplementary Information.

Every number in the paper is a \\AV{key} macro set by \\AtlasSet{key}{value} in a generated file. This script checks:
  1. every \\AV key used in the main text (main.tex, sections/*.tex) and the SI (si.tex, si/*.tex) is defined;
  2. no key is defined twice with different values across the number files (a shared quantity has one value);
  3. the typeset PDFs (main.pdf, si.pdf) print no undefined-key placeholder ([key] boxes) and no '??' reference;
  4. lists the keys used in both main text and SI, with their values, as a sanity table (a number that appears in
     both documents is the same macro and so the same value by construction).
Run from anywhere:  python3 paper-nmi/check_consistency.py   (after build_all.sh or latexmk). Exit code 1 on failure.
"""
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
NUMBER_FILES = sorted((HERE.parent / "paper-dmlr/generated").glob("numbers*.tex")) + \
    sorted((HERE / "generated").glob("numbers*.tex")) + [HERE / "acl_cited.tex"]
MAIN_SRC = [HERE / "main.tex"] + sorted((HERE / "sections").glob("*.tex"))
SI_SRC = [HERE / "si.tex"] + sorted((HERE / "si").glob("*.tex"))
GEN_TABLES = sorted((HERE / "generated").glob("*.tex")) + sorted((HERE.parent / "paper-dmlr/generated").glob("*.tex"))

SET = re.compile(r"\\AtlasSet\{([^}]+)\}\{((?:[^{}]|\{[^{}]*\})*)\}")
USE = re.compile(r"\\AV\{([^}]+)\}")


def strip_comments(text):
    return re.sub(r"(?<!\\)%.*", "", text)


def defined():
    vals = defaultdict(set)
    where = defaultdict(set)
    for f in NUMBER_FILES:
        if not f.exists():
            continue
        for k, v in SET.findall(strip_comments(f.read_text())):
            vals[k].add(v.strip())
            where[k].add(f.name)
    return vals, where


def used(files):
    keys = defaultdict(set)
    for f in files:
        if f.exists():
            for k in USE.findall(strip_comments(f.read_text())):
                keys[k].add(f.relative_to(HERE.parent).as_posix())
    return keys


def pdf_text(pdf):
    if not pdf.exists():
        return None
    return subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout


def main():
    ok = True
    vals, where = defined()
    main_keys, si_keys = used(MAIN_SRC), used(SI_SRC)
    # keys used inside generated tables count too (they are typeset in main or SI)
    tab_keys = used(GEN_TABLES)

    print(f"number files: {len(NUMBER_FILES)}; keys defined: {len(vals)}")
    print(f"keys used: main {len(main_keys)}, SI {len(si_keys)}, generated tables {len(tab_keys)}")

    for name, keys in (("main", main_keys), ("SI", si_keys), ("generated tables", tab_keys)):
        missing = sorted(k for k in keys if k not in vals)
        if missing:
            ok = False
            print(f"\nFAIL: {len(missing)} key(s) used in {name} but never defined:")
            for k in missing:
                print(f"  {k}   ({', '.join(sorted(keys[k]))})")
        else:
            print(f"OK: every key used in {name} is defined")

    clash = {k: v for k, v in vals.items() if len(v) > 1}
    if clash:
        ok = False
        print(f"\nFAIL: {len(clash)} key(s) defined with different values in different files:")
        for k, v in sorted(clash.items()):
            print(f"  {k}: {sorted(v)} in {sorted(where[k])}")
    else:
        print("OK: no key has two different values")

    placeholder = re.compile(r"\[[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+\]")
    for pdf in (HERE / "main.pdf", HERE / "si.pdf"):
        txt = pdf_text(pdf)
        if txt is None:
            ok = False
            print(f"FAIL: {pdf.name} not found (build first)")
            continue
        bad = sorted(set(placeholder.findall(txt)))
        qq = txt.count("??")
        missing_file = sorted(set(re.findall(r"\[[^\]\n]*\.(?:pdf|tex) missing\]", txt)))
        if bad or qq or missing_file:
            ok = False
            print(f"FAIL: {pdf.name}: {len(bad)} key placeholder(s) {bad[:10]}, {qq} '??' reference(s), "
                  f"missing files {missing_file}")
        else:
            print(f"OK: {pdf.name} prints no [key] placeholder, no '??' and no missing-file box")

    for log in (HERE / "main.log", HERE / "si.log"):
        if log.exists():
            t = log.read_text(errors="replace")
            und = re.findall(r"(?:Reference|Citation) `[^']+' on page \d+ undefined", t)
            if und:
                ok = False
                print(f"FAIL: {log.name}: {len(und)} undefined reference(s)/citation(s), e.g. {und[:3]}")
            else:
                print(f"OK: {log.name} has no undefined reference or citation")

    both = sorted(set(main_keys) & set(si_keys))
    print(f"\nKeys used in both main text and SI ({len(both)}); same macro, so the same value in both:")
    for k in both:
        print(f"  {k:45s} {' | '.join(sorted(vals.get(k, {'UNDEFINED'})))}")

    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
