"""Copy main-paper sections into the supplement with cross-references resolved to the main paper's numbers.

Run after main.tex has been compiled (needs main.aux)."""
import re
import sys

aux = open("main.aux").read()
labels = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux)}


def resolve(text):
    def rep(m):
        key = m.group(1)
        if key not in labels:
            sys.exit(f"label {key} not in main.aux")
        return labels[key]
    text = re.sub(r"\\label\{[^}]*\}", "", text)
    text = re.sub(r"\\FloatBarrier", "", text)
    return re.sub(r"\\ref\{([^}]*)\}", rep, text)


for src, dst in [("sections/07_use.tex", "generated/sup_use.tex"),
                 ("sections/datasheet_items.tex", "generated/sup_datasheet.tex")]:
    t = resolve(open(src).read())
    if src.endswith("07_use.tex"):
        # demote to supplement numbering: section -> subsection, subsection -> subsubsection
        # drop the section heading and its one-line intro; subsections become supplement subsections
        t = t[t.index("\\subsection{"):]
    open(dst, "w").write(t)
with open("generated/sup_mainrefs.tex", "w") as f:
    for k, v in labels.items():
        if re.fullmatch(r"[A-Za-z0-9:.\-_]+", k):
            f.write(f"\\expandafter\\def\\csname mainref@{k}\\endcsname{{{v}}}\n")
print("ok", len(labels), "labels")
