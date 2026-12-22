#!/usr/bin/env python3
"""Added after the plan's main run, as planned: models with MTEB tasks missing, against the pick, on the tasks both have.
Usage: python3 mteb_partial.py <blobless clone of github.com/embeddings-benchmark/results> <atlas repo>   (commit 9d0fa11, last before the snapshot)
The control asks how often a model that is worse on all 41 tasks looks better than the pick on such a subset."""
import collections, json, subprocess, sys, yaml
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; G = sys.argv[1]; REPO = Path(sys.argv[2]); C = '9d0fa11'; rng = np.random.default_rng(1)
S = [s for s in yaml.safe_load(open(REPO/'config/sources.yaml'))['sources'] if s['id'] == 'mteb_results'][0]; PIN = dict(S['pinned_tasks'])
snap = json.load(open(REPO/'snapshots/2026-12.2/atlas-2026-12.2.json')); edge = {r['model_id'].lower(): r['model_id'] for r in snap['records'] if r['role'] == 'edge'}
fit = {(r['model_id'], t) for r in snap['records'] if r['quant_method'] == 'none' for t, v in r['compute_fit'].items() if v in ('fits', 'tight')}
files = collections.defaultdict(lambda: collections.defaultdict(list))
for l in subprocess.run(['git','-C',G,'ls-tree','-r',C,'results'], capture_output=True, text=True).stdout.splitlines():
    h, p = l.split('\t'); q = p.split('/')
    if len(q) == 4 and q[3][:-5] in PIN and q[1].replace('__','/').lower() in edge: files[edge[q[1].replace('__','/').lower()]][q[3][:-5]].append(h.split()[2])
need = [h for v in files.values() for x in v.values() for h in x]
for i in range(0, len(need), 1500): subprocess.run(['git','-C',G,'fetch','-q','--no-tags','--no-write-fetch-head','--filter=blob:none','origin',*need[i:i+1500]], check=False)
raw = subprocess.run(['git','-C',G,'cat-file','--batch'], input='\n'.join(need).encode(), capture_output=True).stdout
blob = {}; i = 0
while i < len(raw):
    j = raw.index(b'\n', i); a = raw[i:j].split(); n = int(a[2]); blob[a[0].decode()] = raw[j+1:j+1+n]; i = j+2+n
def main_score(b, task):
    try: rows = json.loads(b)['scores'].get('test') or []
    except Exception: return None
    w = PIN[task]; v = [r['main_score'] for r in rows if r.get('main_score') is not None and (r.get('hf_subset') == w if w else bool(r.get('languages')) and all(str(x).startswith('eng') for x in r['languages']))]
    return float(np.mean(v)) if v else None
X = {}
for m, t in files.items():
    X[m] = {k: v for k, v in ((k, next((s for s in (main_score(blob.get(h, b''), k) for h in hs) if s is not None), None)) for k, hs in t.items()) if v is not None}
full = {m: np.mean(list(v.values())) for m, v in X.items() if len(v) == 41}; part = {m: v for m, v in X.items() if 0 < len(v) < 41}
D = pd.read_csv(HERE/'inputs/scores.csv'); s0 = D[D.metric == 'mteb_mean'].set_index('model').value
chk = [abs(full[m]-(s0[m] if s0[m] <= 1 else s0[m]/100)) for m in full if m in s0.index]; print('complete', len(full), 'partial', len(part), 'max difference from the atlas mean', max(chk))
out = []
for dev in ['sbc_4g','sbc_8g','phone_8g','jetson_8g','cpu_4c_8g','apple_8g','cpu_4c_16g','apple_16g','gpu_8g','gpu_16g']:
    f = [m for m in full if (m, dev) in fit]
    if not f: continue
    pick = max(f, key=full.get)
    for m, v in part.items():
        if (m, dev) not in fit: continue
        k = sorted(v); d = np.array([v[t]-X[pick][t] for t in k]); ctrl = np.mean([np.mean([X[c][t]-X[pick][t] for t in k]) > 0 for c in f if c != pick])
        lo = np.percentile(rng.choice(d, (4000, len(d))).mean(1), 2.5) if len(d) > 1 else np.nan
        out.append(dict(device=dev, pick=pick, model=m, tasks=len(k), diff=round(d.mean()*100, 2), lo=round(lo*100, 2), wins=int((d > 0).sum()), control_false_rate=round(float(ctrl), 3)))
O = pd.DataFrame(out); O.to_csv(HERE/'mteb_partial.csv', index=False)
for dev, g in O.groupby('device'):
    b = g[g['diff'] > 0]; e = g[g.tasks >= 10]; print(dev, g.pick.iloc[0], 'partial that fit', len(g), 'ahead on shared', len(b), 'expected by control', round(g.control_false_rate.sum(), 1), '| >=10 tasks', len(e), 'ahead', int((e['diff'] > 0).sum()), 'lo>0', int((e.lo > 0).sum()))
print(O[(O.device == 'cpu_4c_16g')].sort_values('diff', ascending=False).head(15).to_string())
