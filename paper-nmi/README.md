# Atlas paper for Nature Machine Intelligence (draft)

Local AI beyond language models: the atlas as a cross-modal resource and the hot-swap router as a system.
Language-model analyses belong to the companion ACL paper and are only cited (`acl_cited.tex`; sync before submission).

Build (after `bash paper-dmlr/build_generated.sh`, which also writes the `nmi.reach.*` keys):

    python3 paper-nmi/nmi_numbers.py          # router numbers -> generated/numbers_nmi.tex
    cd paper-nmi && latexmk -pdf main.tex

Format target (Analysis): about 3,500 words of main text, 6 display items, Methods, up to 10 Extended Data items.
No number is typed into the text; every value is `\AV{key}`.
