# RETIRED (2026-12): si/notes_from_dmlr.tex is now edited by hand and is the source; do not re-run this composer.
"""One-time composer: builds si/notes_from_dmlr.tex from the data-paper sections (relabelled as Supplementary
Notes, duplicates of main/Extended Data items dropped, references remapped). Re-run after editing the data paper."""
import re, pathlib
D = pathlib.Path(__file__).resolve().parents[2] / 'paper-dmlr/sections'
OUT = pathlib.Path(__file__).resolve().parent; OUT.mkdir(exist_ok=True)

def chunks(fname):
    s = (D/fname).read_text()
    parts = re.split(r'(?m)^(?=\\(?:sub)?section\{)', s)
    out = {}
    for p in parts:
        m = re.match(r'\\(sub)?section\{(.*)\}', p)
        if m: out[m.group(2)] = p
        else: out['_pre'] = p
    return out
A = chunks('A_appendix.tex'); S3 = chunks('03_atlas.tex'); S4 = chunks('04_measurements.tex')
S5 = chunks('05_snapshot.tex'); S6 = chunks('06_validation.tex'); S7 = chunks('07_use.tex'); S1 = chunks('01_introduction.tex')
for n,c in [('A',A),('S3',S3),('S4',S4),('S5',S5),('S6',S6),('S7',S7),('S1',S1)]: print(n, list(c))

def demote(t, lvl=1):
    # section -> subsection, subsection -> subsubsection
    return re.sub(r'^\\(?:sub)?section\{', r'\\subsection{', t)
def gap():
    s = S1['Introduction']
    i = s.index('\\paragraph{Why existing resources')
    j = s.index('\\end{table}', i) + len('\\end{table}')
    return '\\subsection{Existing resources}\n' + s[i:j].replace('\\paragraph{Why existing resources do not answer it.} ', '') + '\n'
def body(c, k):  # chunk without its own heading line handling
    return demote(c[k])
NOTES = [
 ('si:scope', 'Scope, taxonomy and existing resources', [gap(), body(S3,'Scope and taxonomy'), body(A,'Full taxonomy'), body(A,'What the catalog holds'), body(S5,'Coverage and evidence gaps')]),
 ('si:records', 'Records, evidence levels and frontier-relative scores', [body(S3,'Records and evidence levels'), body(A,'Record schema'), body(S3,'Frontier-relative scores'), body(A,'Sensitivity of normalized scores')]),
 ('si:license', 'License tiers', [body(S3,'License tiers'), body(A,'License decision procedure and edge cases'), body(S5,'License by area'), body(A,'Licenses and scores')]),
 ('si:tiers', 'Memory fit and device tiers', [body(S3,'Memory fit and device tiers'), body(A,'Compute tiers')]),
 ('si:measure', 'Measurements on GitHub-hosted runners', [demote(S4['Measurements and Pipeline']).replace('{Measurements and Pipeline}','{The runners}'), body(S4,'Quality scored by our harness'), body(S4,'Quantization retention outside text'), body(A,'Retention protocol outside text'), body(S4,'Speed'), body(A,'Speed protocol'), body(A,'Runner hardware and speed rankings'), body(S5,'Measurement fields: speed and non-text retention')]),
 ('si:frontier', 'The frontier per task', [body(S5,'The frontier per task at 16\\,GB'), body(A,'Models behind the frontier table'), body(A,'Frontier on harness-only metrics'), '\\input{si/note_reach}\n']),
 ('si:pace', 'How fast the frontier moves', [body(S5,'How fast the edge frontier moves'), body(A,'How the edge frontier moves over time'), body(A,'Size and release date'), body(A,'How long until a model that fits catches up?'), body(A,'Two years, month by month')]),
 ('si:tenure', 'How long a leader lasts', ['\\input{si/note_tenure}\n']),
 ('si:router', 'The hot-swap router and its session benchmark', ['\\input{si/note_router}\n']),
 ('si:validation', 'Validation of the dataset', [demote(S6['Validation of the Resource']).replace('{Validation of the Resource}','{Checks of annotations, computed fields and joins}'), body(A,'Benchmark matching, reference age and source terms')]),
 ('si:pipeline', 'Pipeline, monthly refresh, corrections and maintenance', [body(S4,'Pipeline and maintenance'), body(A,'Corrections in snapshot \\AV{atlas.version}'), demote(S7['Intended Use, Access, Maintenance and Licensing']).replace('{Intended Use, Access, Maintenance and Licensing}','{Use, access, maintenance and licensing}')] + [body(S7,k) for k in ['Intended uses','Access','Hosting','Maintenance plan','Licenses','Corrections and removal','Reproducibility']] + [body(A,'Datasheet, Croissant record and maintenance')]),
 ('si:site', 'The website and the local toolkit', [body(S4,'The website'), body(A,'What the website returns')]),
 ('si:related', 'Further related work', [body(A,'Closest prior work and further related work')]),
]
# floats that are main/ED items in the NMI paper -> drop; label -> NMI reference
MAIN = {
 'fig:overview': ('Fig.', 'M-fig:map'), 'fig:coverage': ('Extended Data Fig.', 'M-fig:ed-coverage'),
 'tab:frontier': ('Extended Data Table', 'M-tab:ed-frontier'), 'fig:reach': ('Extended Data Fig.', 'M-fig:ed-reach'),
 'fig:retro': ('Fig.', 'M-fig:evidence'), 'fig:fields': ('Fig.', 'M-fig:cpu'),
 'tab:x-scaling': ('Extended Data Table', 'M-tab:ed-scaling'), 'fig:x-lag': ('Extended Data Fig.', 'M-fig:ed-lag'),
 'fig:x-retro-grid': ('Extended Data Fig.', 'M-fig:ed-retro'), 'tab:dmlr-tiersens': ('Extended Data Table', 'M-tab:ed-tiersens'),
 'tab:x-queries': ('Extended Data Table', 'M-tab:ed-queries'), 'tab:dmlr-ret8': ('Extended Data Table', 'M-tab:ed-ret8'),
 'tab:x-toolkit': ('Extended Data Table', 'M-tab:ed-toolkit'),
}
txt = ''
for lab, title, parts in NOTES:
    txt += f'\\section{{{title}}}\n\\label{{{lab}}}\n' + '\n'.join(parts) + '\n\\FloatBarrier\n\n'
# drop duplicate floats
def drop(m):
    f = m.group(0)
    labs = re.findall(r'\\label\{([^}]*)\}', f)
    return '' if any(l in MAIN for l in labs) else f
txt = re.sub(r'\\begin\{(figure\*?|table\*?|center)\}.*?\\end\{\1\}\n?', drop, txt, flags=re.S)
txt = re.sub(r'This section continues [^.]*?\\ref\{[^}]*\}[^.]*?\.\s*', '', txt)
txt = txt.replace('sec:related','si:related').replace('a user, a maintainer or a reviewer','a user or a maintainer')
labels = set(re.findall(r'\\label\{([^}]*)\}', txt))
def kind(l):
    if l.startswith('fig:'): return 'Supplementary Fig.'
    if l.startswith('tab:'): return 'Supplementary Table'
    if l.startswith('eq:'): return 'Supplementary Eq.'
    return 'Supplementary Note'
missing = set()
def fix(m):
    l = m.group(2)
    if l in MAIN:
        k, ml = MAIN[l]; return f'{k}~\\ref{{{ml}}}'
    if l not in labels: missing.add(l)
    return f'{kind(l)}~\\ref{{{l}}}'
txt = re.sub(r'((?:Appendix )?(?:Figure|Fig\.|Table|Section|Appendix|Eq\.|Equation|Sections|Appendices))~\\ref\{([^}]*)\}', fix, txt)
# bare refs
for l in set(re.findall(r'\\ref\{([^}]*)\}', txt)):
    if l in MAIN: txt = txt.replace('\\ref{'+l+'}', '\\ref{'+MAIN[l][1]+'}')
    elif l not in labels and not l.startswith('M-'): missing.add(l)
(OUT/'notes_from_dmlr.tex').write_text(txt)
print('missing', missing); print(len(txt.splitlines()), 'lines')
txt = txt.replace('{generated/', '{\\G/').replace('\\input{sections/datasheet_items}', '\\input{../paper-dmlr/sections/datasheet_items}')
(OUT/'notes_from_dmlr.tex').write_text(txt)
REN = {'{License tiers}\n\\label{sec:license}': '{Tier definitions}\n\\label{sec:license}',
 '{Memory fit and device tiers}\n\\label{sec:tiers}': '{How fit is computed}\n\\label{sec:tiers}',
 '\\subsection{Compute tiers}': '\\subsection{The device tiers}',
 '\\subsection{The frontier per task at 16\\,GB}': '\\subsection{Reach at 16\\,GB}',
 '\\subsection{How fast the edge frontier moves}': '\\subsection{Replaying the snapshot by release date}',
 '\\subsection{How the edge frontier moves over time}': '\\subsection{Questions this note answers}',
 '\\subsection{Pipeline and maintenance}': '\\subsection{The pipeline}',
 '\\subsection{Quantization retention outside text}': '\\subsection{Quantization retention: definition}',
 '\\subsection{Speed}\n': '\\subsection{Speed: harness and prediction}\n',
}
for a,b in REN.items():
    assert a in txt, a
    txt = txt.replace(a,b)
(OUT/'notes_from_dmlr.tex').write_text(txt)
txt = txt.replace('the companion study reports and analyses them', 'the language-model study \\citep{mohapatra2027choosing} reports and analyses them')
ds = (D/'datasheet_items.tex').read_text().replace('Appendix~\\ref{', 'Supplementary Note~\\ref{').replace('Appendix Table~\\ref{', 'Supplementary Table~\\ref{')
(OUT/'datasheet_items.tex').write_text(ds)
txt = txt.replace('\\input{../paper-dmlr/sections/datasheet_items}', '\\input{si/datasheet_items}')
(OUT/'notes_from_dmlr.tex').write_text(txt)
