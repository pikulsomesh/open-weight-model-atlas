#!/usr/bin/env python3
"""Per-source completeness of the atlas's benchmark scores, snapshot 2026-12.2.

Usage: python3 completeness.py <atlas repo checkout> <mteb/results checkout> <probe_rows.tsv> <headline_match_overrides.csv> <src_new.yaml> <catalog commit>
  atlas repo      snapshots/2026-12.2/atlas-2026-12.2.json, docs/reports/recall_sweep.tsv (every leaderboard row left
                  unjoined on 2026-12-09, looked up on the Hub), config/sources.yaml
  mteb checkout   github.com/embeddings-benchmark/results, blobless; commit 9d0fa11 = last before the snapshot
  probe rows      docs/reports/score_probe_rows.tsv on branch claude/project-thread-nk85w2 (read 2026-12-22)
"Small" = at most 10B parameters, whatever the atlas role. Hand lists below hold sizes and joins the Hub lookup could not settle.
"""
import collections, csv, json, re, subprocess, sys, yaml
from pathlib import Path
REPO, MTEB, PROBE, OVR, SRCNEW = map(Path, sys.argv[1:6]); OUT = Path(__file__).resolve().parent
CATALOG = sys.argv[6]   # commit whose bench/catalog.json holds the Hub download counts used
A = json.load(open(REPO/'snapshots/2026-12.2/atlas-2026-12.2.json'))
models, ext, scored = {}, set(), set()
by = collections.defaultdict(set)
for r in A['records']:
    m = r['model_id']
    if m not in models or r['quant_method'] == 'none': models[m] = r
    T = {s['id']: s['title'] for s in r['sources']}
    raw = r.get('raw_scores') or {}
    for k, v in raw.items(): by[T.get(v['source'], '?')].add(m)
    for ns in (r.get('norm_score') or {}).values():
        if ns and ns.get('value') is not None and ns['evidence_level'] in ('MEASURED', 'PUBLISHED'):
            scored.add(m)
            if any(raw.get(c, {}).get('evidence_level') == 'PUBLISHED' for c in ns['components']): ext.add(m)
edge = {m for m, r in models.items() if r['role'] == 'edge'}
low = {m.lower(): m for m in models}
par = lambda m: models[m]['params_total'] or 0
small = {m for m in models if m in edge or 0 < par(m) <= 1e10}
sweep = list(csv.DictReader(open(REPO/'docs/reports/recall_sweep.tsv'), delimiter='\t'))
SRC = [('open_llm_leaderboard_v2','Open LLM','Open LLM Leaderboard v2 (IFEval)'),('timm_imagenet','timm','timm ImageNet results'),
 ('mteb_results','MTEB','MTEB results (English v2)'),('openvlm','OpenCompass','OpenVLM leaderboard'),('lmarena','LMArena','LMArena (text, image, edit)'),
 ('bigcodebench','BigCodeBench','BigCodeBench'),('epoch_benchmarks','Epoch','Epoch AI (GPQA, SWE-bench)'),('vbench','VBench','VBench (T2V, I2V)'),
 ('videomme','Video-MME','Video-MME'),('voicebench','VoiceBench','VoiceBench'),('mmau','MMAU','MMAU v1.5'),('ruler','RULER','RULER'),
 ('longbench_v2','LongBench','LongBench v2'),('omnibench','OmniBench','OmniBench'),('livecodebench','LiveCode','LiveCodeBench')]
# --- hand decisions: score listed, same model cataloged, not taken. value = atlas id (or None = reject the sweep's proposal)
REJECT = {('open_llm_leaderboard_v2','jebish7/Llama-3.1-8B-Instruct'),('open_llm_leaderboard_v2','jebish7/aya-expanse-8b'),
 ('open_llm_leaderboard_v2','jebish7/gemma-2-2b-it'),('open_llm_leaderboard_v2','jebish7/gemma-2-9b-it'),('open_llm_leaderboard_v2','AI-Sweden-Models/Llama-3-8B-instruct'),
 ('open_llm_leaderboard_v2','unsloth/Llama-3.2-1B-Instruct'),
 ('openvlm','PaliGemma-3B-mix-448'),('openvlm','SmolVLM-256M'),('openvlm','SmolVLM-500M'),('openvlm','DeepSeek-VL2'),('mteb_results','manu/bge-m3-custom-fr'),
 ('lmarena','Trinity Large Preview'),('lmarena','DeepSeek-Coder-V2'),('lmarena','Gemma 2 9B IT SimPO'),('lmarena','Qwen1.5-7B-Chat'),
 ('lmarena','SmolLM2 1.7B Instruct'),('lmarena','Mistral 7B Instruct'),('lmarena','Qwen-Image-2.1'),('lmarena','FLUX.1 Kontext [dev]'),
 ('videomme','VideoLLaMA 2 (72B)'),('videomme','Video-XL (7B)'),('voicebench','Ultravox-v0.6-LLaMA-3.3-70B')}
ZERO = {'zai-org/glm-4-9b-chat','zai-org/glm-4-9b-chat-1m'}            # Open LLM rows with a score of 0: failed runs
MISSED = {'lmarena':['lmsys/vicuna-7b-v1.5','mistralai/Mistral-7B-Instruct-v0.1','mistralai/Ministral-8B-Instruct-2410'],
 'videomme':['yifanzhang114/SliME-Llama3-8B'],'voicebench':['THUdyh/Ola-7b'],
 'epoch_benchmarks':['mistralai/Ministral-8B-Instruct-2410']}
FIX = {('epoch_benchmarks','Llama 3-8B'):None}
# not cataloged, open and small by the model's public name or paper; no Hub size available
UNCAT = {'openvlm':'WeMM;mPLUG-Owl2;Monkey-Chat;Monkey;Qwen-VL-Chat;Qwen-VL;MiniGPT-4-v1-7B;MiniGPT-4-v2;OpenFlamingo v2'.split(';'),
 'lmarena':['OpenChat 3.5'],
 'vbench':'LanDiff;CausVid;RepVideo;MAGI-T2V-4.5B-distill;VideoCrafter-2.0;VideoCrafter-1.0;VideoCrafter-0.9;Show-1;OpenSoraPlan V1.1;OpenSoraPlan V1.2;OpenSoraPlan V1.3;HiGen;LaVie;LaVie-Interpolation;InstructVideo (ModelScope);Open-Sora;OpenSora V1.1;TF-T2V;Mira;CogVideo;DynamiCrafter-1024;DynamiCrafter-512;DynamiCrafter-256;DynamiCrafter-CIL-512;SEINE-512x512;SEINE-512x320;Animate-Anything;VideoCrafter-I2V'.split(';'),
 'videomme':'ViLAMP (7B);LinVT (7B);TPO (7B);LiveCC (7B);QuoTA (7B);NVILA (7B);ReTaKe (7B);mPLUG-Owl3 (7B);TimeMarker (8B);Video-XL (7B);LongVA (7B);ShareGemini (7B);VideoChat2-Mistral (7B);ST-LLM (7B);Qwen-VL-Chat (7B)'.split(';'),
 'mmau':'Audio Flamingo 2 (3B);Audio Flamingo Chat (1B);M2UGen (7B);LTU (7B);MusiLingo (7B);MuLLaMa (7B);GAMA (7B);GAMA-IT (7B);Audio-Thinker (8.4B)'.split(';'),
 'voicebench':'Lyra-Base;Lyra-Mini;DiVA;Freeze-Omni;Ichigo;Mair-hub-0.5B-Omni;LLaMA-Omni;SLAM-Omni;Mini-Omni;Mini-Omni2'.split(';'),
 'ruler':['LWM (7B)'],'omnibench':'OpenOmni (7B);AnyGPT (7B);UnifiedIO2-large (1.1B);UnifiedIO2-xlarge (3.2B);UnifiedIO2-xxlarge (6.8B)'.split(';')}
# sweep "found" hits that are a different model from the row (large or closed model, or a stray copy)
WRONGHIT = {('epoch_benchmarks','Muse Spark Open'),('epoch_benchmarks','DeepSeek V4 Flash 0731'),('epoch_benchmarks','DBRX'),('lmarena','MiniMax-M1'),
 ('vbench','Luma'),('voicebench','LFG-1'),('videomme','Video-CCAM (14B)'),('videomme','VideoLLaMA 2 (72B)'),('videomme','SliME (8B)'),('videomme','Video-XL (7B)')}
timm_noparam = 'coat_'
PV = {r['model']: float(r['value']) for r in csv.DictReader(open(PROBE), delimiter='\t') if r['source'] == 'mteb'}   # pinned tasks with English test scores, all revisions joined
rows = []; detail = []; newly = collections.defaultdict(set); unc_all = {}
BAR = {'timm_imagenet': lambda p: (500, 3)}
def textbar(p): return (100,3) if p<=1 else (200,5) if p<=4 else (300,8) if p<=7 else (500,10)
def vlmbar(p): return (100,3) if p<=4 else (200,5)
for sid, t, name in SRC:
    got = set().union(*[v for k, v in by.items() if k.startswith(t)])
    taken = got & small
    miss, unc, gone, why = {}, {}, 0, collections.Counter()
    for m in MISSED.get(sid, []):
        if m in models and m not in got: miss[m] = 'display name not joined'
    for r in (x for x in sweep if x['source'] == sid):
        k = (sid, r['source_model']); m = low.get(r['hf_id'].lower())
        if k in REJECT or k in FIX: continue
        if r['source_model'] in UNCAT.get(sid, []): unc[r['source_model']] = r; continue
        if k in WRONGHIT: continue
        if m:
            if m in got or m not in small: continue
            if m in ZERO: why['score of 0 (failed run)'] += 1; continue
            miss[m] = ('awaiting review' if r['status']=='pending_review' else 'repository renamed or copied' if r['hf_hint'] and '/' in r['hf_hint'] else 'display name not joined')
        elif r['params_b'] and float(r['params_b']) <= 10: unc[r['hf_id'].lower()] = r
        elif sid=='timm_imagenet' : unc[r['source_model']] = r if r['status']=='found' else r
        elif sid=='open_llm_leaderboard_v2' and not r['params_b']: gone += 1
    if sid == 'voicebench':
        for m in list(miss):
            if 'ultravox' in m: miss[m] = 'withheld: size record wrong'
    if sid == 'mteb_results':
        S = [s for s in yaml.safe_load(open(REPO/'config/sources.yaml'))['sources'] if s['id']==sid][0]; P = {x for x,_ in S['pinned_tasks']}
        d = collections.defaultdict(lambda: collections.defaultdict(set))
        for l in subprocess.run(['git','-C',str(MTEB),'ls-tree','-r','--name-only','9d0fa11'],capture_output=True,text=True).stdout.splitlines():
            p = l.split('/')
            if len(p)==4 and p[0]=='results' and p[3].endswith('.json') and p[3]!='model_meta.json': d[p[1]][p[2]].add(p[3][:-5])
        meta = json.load(open(OUT/'mteb_meta.json')); partial=set(); other=set(); unc={}; upart=0; uother=0; unk=0
        for f, v in d.items():
            mid = f.replace('__','/'); m = low.get(mid.lower()); n = len(P & set().union(*v.values()))
            if m:
                if m in small and m not in got:
                    if n == 41 and PV.get(m, 41) == 41: miss[m] = 'results split over model revisions'
                    elif n: partial.add(m)
                    else: other.add(m)
                continue
            mt = meta.get(f) or {}; np = mt.get('n_parameters')
            if mt.get('open_weights') is False or (np and np > 1e10): continue
            if not np and n: unk += 1; continue
            if n == 41: unc[mid] = {'params_b': np/1e9, 'created': mt.get('release_date') or '', 'downloads':'', 'likes':'', 'gguf_repos':''}
            elif n: upart += 1
        S_MT = dict(partial=partial, other=other, upart=upart, unk=unk)
        why['incomplete: some of the 41 tasks missing (cataloged)'] = len(partial); why['incomplete (not cataloged)'] = upart
    below = qual = 0; known=0
    for k, r in unc.items():
        p = float(r['params_b'] or 1)
        if p <= 4 or r.get('gguf_repos'): qual += 1
        if r['downloads']!='' :
            known += 1; b = (500,3) if sid=='timm_imagenet' else vlmbar(p) if sid in('openvlm','videomme','voicebench') else textbar(p)
            below += float(r['downloads'] or 0) < b[0] or float(r['likes'] or 0) < b[1]
        unc_all[k.lower()] = (sid, r, p <= 4 or bool(r.get('gguf_repos')))
        detail.append((name,'not cataloged',k,r['params_b'],r['created'],r['downloads'],r['likes'],''))
    for m, w in miss.items(): detail.append((name,'missed',m,round(par(m)/1e9,3),models[m]['release_date'],'','',w)); newly[sid].add(m)
    for m in taken: detail.append((name,'taken',m,round(par(m)/1e9,3),models[m]['release_date'],'','',models[m]['role']))
    tot = len(taken)+len(miss)+len(unc)
    y26 = sum((models[m]['release_date'] or '').startswith('2026') for m in taken|set(miss)) + sum((r['created'] or '').startswith('2026') for r in unc.values())
    rows.append(dict(source=name, small_listed=tot, taken=len(taken), taken_edge=len(taken&edge), missed=len(miss), missed_edge=len(set(miss)&edge),
       not_cataloged=len(unc), uncat_qualify=qual, uncat_popularity_known=known, uncat_below_bar=below, no_longer_on_hub=gone,
       join_rate_cataloged=round(100*len(taken)/max(1,len(taken)+len(miss)),1), listed_2026=y26,
       reasons='; '.join(f'{a}: {b}' for a,b in collections.Counter(miss.values()).most_common()), excluded=dict(why)))
def w(fn, rs):
    with open(OUT/fn,'w',newline='') as f:
        x = csv.DictWriter(f, fieldnames=list(rs[0])); x.writeheader(); x.writerows(rs)
w('per_source.csv', rows)
with open(OUT/'per_model.csv','w',newline='') as f:
    x=csv.writer(f); x.writerow('source status model params_b released downloads likes note'.split()); x.writerows(sorted(map(tuple,map(lambda t:[str(i) for i in t],detail))))
# ---- boards not read
B = collections.defaultdict(set)
for r in csv.DictReader(open(PROBE), delimiter='\t'): B[r['source']].add(r['model'])
new = {s['id']: s for s in yaml.safe_load(open(SRCNEW))['sources']}
ids = lambda t: {low[x.lower()] for x in re.findall(r'huggingface\.co/([\w.-]+/[\w.-]+)', t) if x.lower() in low}
L = OUT/'inputs'
B['OmniDocBench (GitHub)'] = {low[v.lower()] for v in new['omnidocbench']['aliases'].values() if v.lower() in low} | ids(open(L/'lb_OmniDocBench.txt').read())
B['Roboflow COCO (GitHub)'] = {low[v.lower()] for v in new['roboflow_coco']['aliases'].values() if v.lower() in low}
B['Gruber 2026 rerankers (paper)'] = {low[r['hf_id'].lower()] for r in new['gruber_rerank_2026']['rows'] if r['hf_id'].lower() in low}
ep = json.load(open(L/'lb_evalplus.github.io.txt')); B['EvalPlus (GitHub)'] = {low[k.lower()] for v in ep.values() for k in re.findall(r'huggingface\.co/([\w.-]+/[\w.-]+)', v.get('link') or '') if k.lower() in low}
B.pop('mteb', None)
un = [dict(board=b, in_atlas=len(m), small_edge=len(m&edge), no_outside_score=len((m&edge)-ext), no_score_at_all=len((m&edge)-scored),
      areas=dict(collections.Counter(models[x]['area'] for x in (m&edge)-ext))) for b, m in B.items()]
un.sort(key=lambda r: -r['no_outside_score']); w('unread_boards.csv', un)
# ---- headline sensitivity
j = set().union(*newly.values()) & edge; unread = set().union(*B.values()) & edge
def line(lab, add, n=None, k=0):
    e = (ext|add)&edge; s = (scored|add)&edge; N = len(edge)+k
    e26 = {m for m in edge if (models[m]['release_date'] or '').startswith('2026')}
    return dict(case=lab, edge_models=N, outside=len(e)+k, outside_pct=round(100*(len(e)+k)/N,1), any=len(s)+k, any_pct=round(100*(len(s)+k)/N,1),
      y2026=len(e26&e) if not k else '', y2026_n=len(e26) if not k else '')
q = [(s, r) for s, r, ok in unc_all.values() if ok]
sens = [line('As published', set()), line('+ joins the atlas missed in its own sources', j), line('+ any MTEB result on the pinned tasks', j|(S_MT['partial']&edge)),
  line('+ boards not read (Hub boards, OmniDocBench, Roboflow, EvalPlus, one reranker paper)', j|(S_MT['partial']&edge)|unread),
  line('Row 2, and catalog every small model its sources list', j, k=len(q))]
cat = json.loads(subprocess.run(['git','-C',str(REPO),'show',CATALOG+':bench/catalog.json'],capture_output=True,text=True).stdout)['models']
dl = {m['model_id']: m.get('hf_downloads') or 0 for m in cat if m['model_id'] in edge and m.get('hf_downloads')}
D = sum(dl.values()); PT = S_MT['partial'] & edge
for r, a in zip(sens, [set(), j, j|PT, j|PT|unread, None]):
    r['outside_downloads_pct'] = '' if a is None else round(100*sum(v for m, v in dl.items() if m in ext|a)/D, 1)
    r['any_downloads_pct'] = '' if a is None else round(100*sum(v for m, v in dl.items() if m in scored|a)/D, 1)
top = sorted(dl, key=dl.get, reverse=True)[:100]
TOP = [sum(m not in scored|a for m in top) for a in (set(), j, j|PT, j|PT|unread)]
w('headline_sensitivity.csv', sens)
area = []
for a in sorted({r['area'] for r in models.values()}):
    E = {m for m in edge if models[m]['area']==a}
    area.append(dict(area=a, edge=len(E), outside=len(E&ext), after_missed=len(E&(ext|j)), after_unread=len(E&(ext|j|S_MT['partial']|unread)), pct_before=round(100*len(E&ext)/len(E),1), pct_after=round(100*len(E&(ext|j|S_MT['partial']|unread))/len(E),1)))
w('by_area.csv', area)
json.dump(dict(edge_with_downloads=len(dl), top100_unscored_by_case=TOP, mteb_partial=len(S_MT['partial']&edge), mteb_other=len(S_MT['other']&edge), mteb_uncat_unknown=S_MT['unk'], union_missed_edge=len(j), missed_newly_outside=len(j-ext), missed_newly_scored=len(j-scored),
  unread_union=len(unread), unread_newly_outside=len(unread-ext-j), uncat_unique=len(unc_all), uncat_qualify=len(q),
  taken_unique=len({m for s,t,n in SRC for k,v in by.items() if k.startswith(t) for m in v}&small), years={y:[len({m for m in edge if (models[m]['release_date'] or '')[:4]==y}), len({m for m in edge&ext if models[m]['release_date'][:4]==y}), len({m for m in edge&(ext|j) if models[m]['release_date'][:4]==y}), len({m for m in edge&(ext|j|unread|S_MT['partial']) if models[m]['release_date'][:4]==y})] for y in '2022 2023 2024 2025 2026'.split()}), open(OUT/'summary.json','w'), indent=1)
