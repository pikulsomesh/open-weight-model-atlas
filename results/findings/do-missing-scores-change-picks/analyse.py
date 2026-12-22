#!/usr/bin/env python3
"""Picks before and after each fill, classes, sizes and chance baselines. See PLAN.md. No network.

Usage: python3 analyse.py <atlas repo with snapshots/2026-12.2>      reads inputs/, writes result.json, slots.csv, boards.csv, baselines.csv, coverage_curve.csv"""
import collections, json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; REPO = Path(sys.argv[1]); rng = np.random.default_rng(20261222); DRAWS = 10000
D = pd.read_csv(HERE/'inputs/scores.csv', keep_default_na=False); F = pd.read_csv(HERE/'inputs/fit.csv')
TASKS = {'text.chat':['lmarena_text','ifeval'],'text.reasoning':['gpqa_diamond'],'text.coding':['swebench_verified','bigcodebench_complete'],'text.long_context':['ruler_128k','longbench_v2'],
 'speech.asr':['open_asr_wer','librispeech_clean_wer'],'speech.tts':['tts_utmos','tts_intel_wer'],'speech.voice_cloning':['speaker_sim','clone_wer'],'speech.s2s':['voicebench'],
 'vision.vqa':['mmmu_val'],'vision.reasoning':['mathvista'],'vision.ocr_document':['ocrbench','omnidocbench'],'vision.classification_detection':['imagenet_top1','coco_box_map'],
 'vision.segmentation':['ade20k_miou','coco_box_miou'],'imagegen.t2i':['t2i_arena','clipscore_parti'],'imagegen.editing':['edit_arena','magicbrush_dino'],'video.t2v':['vbench_total'],'video.i2v':['vbench_i2v'],
 'video.understanding':['videomme'],'audio.understanding':['mmau'],'audio.music_gen':['clap_musiccaps'],'multimodal.generalist':['omnibench'],'retrieval.embeddings':['mteb_mean'],'retrieval.reranking':['rerank_ndcg10','beir8_ndcg10']}
LOWER = {'open_asr_wer','librispeech_clean_wer','tts_intel_wer','clone_wer'}; ARENA = {'lmarena_text','t2i_arena','edit_arena'}
DEV = ['sbc_4g','sbc_8g','phone_8g','jetson_8g','cpu_4c_8g','apple_8g','cpu_4c_16g','apple_16g','gpu_8g','gpu_16g']; MAIN = 'cpu_4c_16g'
FILLS = {'before':['base'],'F1':['base','F1'],'F2':['base','F1','F2']}
RET = {(m, d): (r if r == r else None) for m, d, r in F[['model','device','retention']].itertuples(index=False)}
P = D.drop_duplicates('model').set_index('model').params_b.to_dict(); YEAR = {m: str(r)[:4] for m, r in D.drop_duplicates('model').set_index('model').released.items()}
BASEC = set(D[D.base_checkpoint == 1].model); EDGE = set(D[D.role == 'edge'].model)

def table(fills):
    x = D[D.fill.isin(fills)]; return {k: dict(zip(g.model, g.value)) for k, g in x.groupby('metric')}
def norm(k, v, ref):
    if k in ARENA: return min(100, 200/(1+10**((ref-v)/400)))
    return min(100, 100*ref/v if k in LOWER else 100*v/ref)
def refs(T):
    out = {}
    for k, s in T.items():
        c = [v for m, v in s.items() if m not in BASEC]
        if c: out[k] = min(c) if k in LOWER else max(c)
    return out
def scores(T, R, task):
    """atlas rule: mean of the available primary metrics, for original weights"""
    x = collections.defaultdict(list)
    for k in TASKS[task]:
        for m, v in T.get(k, {}).items():
            if m not in BASEC or not task.startswith('text'): x[m].append(norm(k, v, R[k]))
    return {m: sum(v)/len(v) for m, v in x.items() if m in EDGE}
def ranked(sc, dev, full=False):
    c = [(-(sc[m]*(1 if full else RET[m, dev])), P[m], m) for m in sc if (m, dev) in RET and (full or RET[m, dev] is not None)]
    return sorted(c)
def better(k, a, b): return a < b if k in LOWER else a > b

def main(full=False, material=2.0, commercial=False):
    T = {f: table(v) for f, v in FILLS.items()}
    if commercial:
        ok = set(D[D.license.isin(['A','B'])].model); T = {f: {k: {m: v for m, v in s.items() if m in ok} for k, s in t.items()} for f, t in T.items()}
    R = {f: refs(t) for f, t in T.items()}; rows = []
    for task in TASKS:
        S = {f: scores(T[f], R[f], task) for f in FILLS}
        for d in DEV:
            b = ranked(S['before'], d, full); p0 = b[0][2] if b else None
            for f in ('F1','F2'):
                a = ranked(S[f], d, full); p2 = a[0][2] if a else None; newm = [m for _,_,m in a if m not in S['before']]
                newsc = [m for _,_,m in a if any(m in T[f].get(k, {}) and m not in T['before'].get(k, {}) for k in TASKS[task])]
                row = dict(fill=f, task=task, device=d, before=p0, after=p2, scored_before=len(b), scored_after=len(a), new_models=len(newm), touched=bool(newsc))
                if p0 is None: row['cls'] = 'NO PICK' if p2 is None else 'FIRST PICK'
                elif p2 == p0: row['cls'] = 'STAY'
                else:
                    sh = [k for k in TASKS[task] if p0 in T[f].get(k, {}) and p2 in T[f].get(k, {})]
                    g = {k: (T[f][k][p0], T[f][k][p2]) for k in sh}
                    r0 = 1 if full else RET[p0, d]; r2 = 1 if full else RET[p2, d]
                    gains = {k: norm(k, v2, R[f][k])*r2 - norm(k, v0, R[f][k])*r0 for k, (v0, v2) in g.items()}
                    row.update(shared=json.dumps(g), gain=round(np.mean(list(gains.values())), 2) if gains else None)
                    was = p2 in S['before']
                    row['cls'] = 'SOURCE ONLY' if was else 'CANNOT TELL' if not sh else 'HIDDEN' if row['gain'] > 0 else 'SOURCE ONLY'
                    row['material'] = bool(gains and row['gain'] >= material)
                    row['beaten_on_first_source'] = None if not was else {k: (T['before'][k].get(p0), T['before'][k].get(p2)) for k in TASKS[task] if k in T['before']}
                rows.append(row)
    return pd.DataFrame(rows), T, R

def tally(X, text):
    x = X[X.task.str.startswith('text') == text]; out = {}
    for f, g in x.groupby('fill'):
        h = g[~g.cls.isin(['NO PICK','FIRST PICK'])]; m = h[h.device == MAIN]
        ch = lambda z, c: int((z.cls == c).sum())
        out[f] = dict(slots=len(h), slots_touched=int(h.touched.sum()), tasks=int(h.task.nunique()), tasks_main=len(m), tasks_touched=sorted(h[h.touched].task.unique()), first_picks=int((g.cls=='FIRST PICK').sum()),
            slot_classes={c: ch(h, c) for c in ('STAY','HIDDEN','SOURCE ONLY','CANNOT TELL')}, main_classes={c: ch(m, c) for c in ('STAY','HIDDEN','SOURCE ONLY','CANNOT TELL')},
            hidden_material=int((h.cls.eq('HIDDEN') & h.material.eq(True)).sum()), hidden_gain_median=None if not ch(h,'HIDDEN') else float(h[h.cls=='HIDDEN'].gain.median()), tasks_changed_any={c: sorted(h[h.cls==c].task.unique()) for c in ('HIDDEN','SOURCE ONLY','CANNOT TELL')})
    return out

def baseline(T, R, metric, task, k_new, strat=False, full=False):
    """one yardstick: hide as many random models as were filled; joint over devices. Returns observed and null number of devices whose pick changes, and points lost."""
    s = {m: norm(metric, v, R[metric]) for m, v in T[metric].items() if m in EDGE and any((m, d) in RET for d in DEV) and (m not in BASEC or not task.startswith('text'))}
    M = sorted(s); ix = {m: i for i, m in enumerate(M)}; new = [m for m in M if m in k_new]
    if not new or len(new) == len(M): return None
    W = np.full((len(DEV), len(M)), -np.inf)
    for j, d in enumerate(DEV):
        for m in M:
            if (m, d) in RET and (full or RET[m, d] is not None): W[j, ix[m]] = s[m]*(1 if full else RET[m, d])
    use = [j for j in range(len(DEV)) if np.isfinite(W[j]).any() and np.isfinite(np.delete(W[j], [ix[m] for m in new])).any()]
    W = W[use]; top = W.max(1)
    def ev(h):
        w = W.copy(); w[:, h] = -np.inf; b = w.max(1); ok = np.isfinite(b); return ((b < top-1e-9) | ~ok).sum(), np.where(ok, top-b, np.nan), ((b < top-1e-9)|~ok)[np.array(use) == DEV.index(MAIN)].any()
    obs = ev([ix[m] for m in new]); yr = np.array([YEAR[m] for m in M]); idx = [np.where(yr == y)[0] for y in sorted(set(yr))]; cnt = [sum(YEAR[m] == y for m in new) for y in sorted(set(yr))]
    n = []; l = []; mn = []
    for _ in range(DRAWS):
        h = np.concatenate([rng.choice(i, c, replace=False) for i, c in zip(idx, cnt) if c]) if strat else rng.choice(len(M), len(new), replace=False)
        a, b, c = ev(h); n.append(a); l.append(np.nanmean(b)); mn.append(c)
    return dict(metric=metric, task=task, scored=len(M), newly=len(new), devices=len(use), obs_changed=int(obs[0]), obs_main=bool(obs[2]), obs_loss=round(float(np.nanmean(obs[1])), 2), chance_changed=round(float(np.mean(n)), 2), chance_main=round(float(np.mean(mn)), 3),
        chance_lo=float(np.percentile(n, 2.5)), chance_hi=float(np.percentile(n, 97.5)), p_ge=round(float((np.array(n) >= obs[0]).mean()), 4), p_le=round(float((np.array(n) <= obs[0]).mean()), 4), chance_loss=round(float(np.mean(l)), 2), strat=strat), np.array(n), np.array(mn)

def boards(T2):
    """each new board alone: P0 the old pick, P1 best on the board among models the atlas had scored for the task, P2 best on it among all"""
    out = []; T0 = table(['base','F1']); R0 = refs(T0); bt = {'open_asr_wer':'speech.asr','omnidocbench':'vision.ocr_document','coco_box_map':'vision.classification_detection','beir8_ndcg10':'retrieval.reranking'}
    for k, g in D[D.fill == 'F3'].groupby('metric'): bt[k] = g.note.iloc[0]
    for k, task in bt.items():
        g = D[(D.metric == k)]; s = dict(zip(g.model, g.value)); r = (min if k in LOWER else max)(s.values()); s0 = scores(T0, R0, task)
        for d in DEV:
            n = {m: norm(k, v, r) for m, v in s.items() if m in EDGE}
            al = ranked(n, d, True); kn = [x for x in al if x[2] in s0]; b = ranked(s0, d)
            if not al or not b: continue
            p0 = b[0][2]; p2 = al[0][2]; p1 = kn[0][2] if kn else None
            out.append(dict(board=k, task=task, device=d, on_board=len(al), known=len(kn), p0=p0, p0_on_board=p0 in s, p0_score=s.get(p0), p1=p1, p1_score=s.get(p1), p2=p2, p2_score=s[p2],
                hidden=None if p1 is None else p1 != p2 and -al[0][0] > -kn[0][0]+1e-9, hidden_gain=None if p1 is None else round(-al[0][0]+kn[0][0], 2), chance_hidden=None if not kn else round(1-len(kn)/len(al), 3),
                source_changed=None if len(kn) < 2 or p0 not in s else p0 != p1, chance_source=None if len(kn) < 2 or p0 not in s else round(1-1/len(kn), 3), source_gain=None if p0 not in s or not kn else round(-kn[0][0]-n[p0], 2)))
    return pd.DataFrame(out)

def curve(T, R):
    out = []
    for task, ks in TASKS.items():
        for k in ks:
            s = [(norm(k, v, R[k])) for m, v in T.get(k, {}).items() if m in EDGE and (m, MAIN) in RET and (m not in BASEC or not task.startswith('text'))]
            if len(s) < 20: continue
            s = np.array(s)
            for c in (.114, .2, .5):
                n = max(1, round(c*len(s))); L = np.array([s.max()-rng.choice(s, n, replace=False).max() for _ in range(DRAWS)])
                out.append(dict(task=task, metric=k, models=len(s), coverage=c, kept=n, pick_changes=round(float((L > 1e-9).mean()), 3), mean_loss=round(L.mean(), 2), p90_loss=round(float(np.percentile(L, 90)), 2)))
    return pd.DataFrame(out)

if __name__ == '__main__':
    X, T, R = main()
    A = json.load(open(REPO/'snapshots/2026-12.2/atlas-2026-12.2.json')); C = collections.defaultdict(dict)       # check against the published snapshot
    for c in A['cells']:
        if c['norm_score'] is not None: C[c['sub_area'], c['compute_tier']][c['model_id']] = c['norm_score']
    bad = []; n = 0
    for r in X[X.fill == 'F1'].itertuples():
        t = C.get((r.task, r.device), {}); n += 1; mx = max(t.values()) if t else None
        if (r.before is None) != (not t) or (t and t.get(r.before, -1) < mx-.02): bad.append((r.task, r.device, r.before, t.get(r.before), max(t, key=t.get) if t else None, mx))
    print('slots checked against the snapshot', n, 'mismatches', len(bad), bad[:8])
    X.to_csv(HERE/'slots.csv', index=False); res = dict(mismatch=len(bad), checked=n, nontext=tally(X, False), text=tally(X, True))
    for nm, kw in dict(full_size=dict(full=True), commercial=dict(commercial=True), material1=dict(material=1), material5=dict(material=5)).items():
        res['sens_'+nm] = tally(main(**kw)[0], False)
    B = []; NN = collections.defaultdict(list)
    for strat in (False, True):
        for task, ks in TASKS.items():
            for k in ks:
                nw = set(D[(D.metric == k) & (D.fill == 'F1')].model); r = baseline(T['F1'], R['F1'], k, task, nw, strat) if k in T['F1'] and nw else None
                if r: B.append({**r[0], 'view': 'F1 same source'}); NN['F1', strat, task[:4] == 'text'].append(r[1:])
    bo = boards(T); bo.to_csv(HERE/'boards.csv', index=False)
    for strat in (False, True):
        for k, g in bo.groupby('board'):
            task = g.task.iloc[0]; Tk = {k: dict(zip(D[D.metric == k].model, D[D.metric == k].value))}; s0 = scores(T['F1'], R['F1'], task)
            r = baseline(Tk, refs(Tk), k, task, set(Tk[k]) - set(s0), strat, True)
            if r: B.append({**r[0], 'view': 'board'}); NN['board', strat, False].append(r[1:])
    B = pd.DataFrame(B); B.to_csv(HERE/'baselines.csv', index=False)
    for key, v in NN.items():
        g = B[(B.view == ('F1 same source' if key[0] == 'F1' else 'board')) & (B.strat == key[1]) & (B.task.str.startswith('text') == key[2])]; tot = sum(a for a, _ in v); mt = sum(b.astype(int) for _, b in v)
        res[f'chance_{key[0]}_{"byyear" if key[1] else "random"}_{"text" if key[2] else "nontext"}'] = dict(yardsticks=len(v), obs=int(g.obs_changed.sum()), of=int(g.devices.sum()), chance=float(tot.mean()), lo=float(np.percentile(tot, 2.5)), hi=float(np.percentile(tot, 97.5)), p_ge=float((tot >= g.obs_changed.sum()).mean()), p_le=float((tot <= g.obs_changed.sum()).mean()),
            main_obs=int(g.obs_main.sum()), main_chance=float(mt.mean()), main_lo=float(np.percentile(mt, 2.5)), main_hi=float(np.percentile(mt, 97.5)))
    c = curve(T['F2'], R['F2']); c.to_csv(HERE/'coverage_curve.csv', index=False)
    json.dump(res, open(HERE/'result.json', 'w'), indent=1, default=str); print(json.dumps(res, indent=1, default=str))
