# Atlas data paper (DMLR / arXiv)

Data paper for the Open-Weight Model Atlas, in the DMLR template (`dmlr2e.sty`, vendored unchanged
from github.com/JmlrOrg/dmlr-style-file; checksum in `dmlr2e.SHA256`). Single-blind: the author
block is real. Language-model selection results live in a companion study, not here.

## Build

```bash
bash build_generated.sh          # figures, tables and numbers -> generated/
latexmk -pdf main.tex            # arXiv preprint layout (no OpenReview line)
```

`build_generated.sh` checks out the paper code at commit `3998dd9` and overlays
`site/data/atlas.json` from `cd2fa04` (snapshot 2026-12). This reproduces every number of the
earlier preprint (r38) exactly. Do not generate from `main`: its newer `calibration.csv` changes
the speed numbers.

`dmlr_figures.py` runs `paper/figures.py` from that checkout, drops the language-model quantization
marks from the shared figures, and adds the data-paper outputs (`numbers_dmlr.tex`, non-text int8
retention table, speed-field figure, runner-rank table without quality rows).

The author email and city are read from `contact.tex` and `location.tex` (both git-ignored, one line each). The built PDF is not committed because it carries the email.

For the DMLR submission build with
`latexmk -pdf -pdflatex='pdflatex %O "\def\DMLRSUBMIT{}\input{%S}"' main.tex` to restore the OpenReview line.

See `RELEASE.md` for the snapshot DOI.
