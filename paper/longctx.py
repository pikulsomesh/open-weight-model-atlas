"""Long-context fit per edge hardware tier (appendix app:x-longctx; keys x.lc.*).

The atlas fits every text file at a 4,096-token key-value (KV) cache (config/pipeline.yaml memory_model). This
module asks which text models still fit each edge tier at 32k and 128k tokens, and how the best model that fits,
and its score, change. Existing data only; every fit here is PREDICTED.

Memory model, per published file of a text model (same as pipeline/classify.py, only the context changes):
    need(ctx) = file size + runtime overhead (0.5 GB) + KV(ctx) + attention-mask buffer(ctx)
    KV(ctx)   = 2 (K and V) x layers x KV heads x head dim x bytes per element x ctx, from config.json.
The snapshot does not store the architecture fields, but the pipeline computed KV(4096) from them, so
KV(4096) = min_mem_gb - disk_gb - overhead recovers it exactly up to rounding (0.01 GB; e.g. Llama-3.1-8B
0.537 GB = 2 x 32 x 8 x 128 x 2 B x 4096). We take the median over a model's files (they share one config).
KV scales linearly with context. The compute buffer assumes flash attention (llama.cpp's default, and required
for a quantized V cache): it stays at the 4k overhead plus an f16 KQ mask of ctx x 512 (micro-batch) x 2 bytes.
A model also needs a native window (config max_position_embeddings, the record's context_length) of at least
the context. Fit = need <= the tier's usable memory ('tight' counts, as in fitting_models), files of >= 3.5 bits,
the tier must support the file format, as in the pipeline.

Conservative in two ways, stated in the text: sliding-window (Gemma 2/3) and hybrid state-space/linear-attention
layers (e.g. Granite 4 H, LFM2, Falcon-H1) are counted as full-attention layers, so their KV is overstated; and
rope-scaled windows that keep a short max_position_embeddings are not credited.
"""
from __future__ import annotations

import statistics
from collections import Counter, defaultdict
from pathlib import Path

import yaml

CTXS = (4096, 32768, 131072)
CTX_LABEL = {4096: "4k", 32768: "32k", 131072: "128k"}
NATIVE_MIN = {4096: 0, 32768: 32000, 131072: 128000}   # 32,000 / 128,000-token windows count as 32k / 128k
UBATCH = 512
PROXY_TASKS = {"text.summarization"}   # borrows its models' chat scores (no benchmark of its own), so it repeats chat
MIN_FIT_BITS = 3.5
SCORED_LEVELS = ("MEASURED", "PUBLISHED")
LC_METRICS = ("ruler_128k", "longbench_v2")
METRIC_LABEL = {"ruler_128k": "RULER 128k", "longbench_v2": "LongBench v2"}
# families whose attention is partly sliding-window or not attention at all (KV overstated by the full-attention rule)
NONFULL = ("gemma-2", "gemma-3", "gemma2", "gemma3", "granite-4.0-h", "granite-4-h", "lfm2", "falcon-h1", "jamba",
           "zamba", "nemotron-h", "qwen3-next", "mamba", "rwkv", "recurrentgemma", "hymba")


def _cfg(root):
    pipe = yaml.safe_load((root / "config/pipeline.yaml").read_text())
    ct = yaml.safe_load((root / "config/compute_tiers.yaml").read_text())
    return pipe, ct


def _usable(t, fb):
    v = (t.get("usable_mem_gb") or {}).get("value")
    if v is not None:
        return float(v)
    c = fb["by_class"].get(t["class"], {})
    return t["memory_gb"] * c["share"] if "share" in c else t["memory_gb"] - c.get("reserve_gb", 0)


def _bits(r):
    b = r.get("bits_per_weight") or r.get("quant_bits")
    return float(b) if b else 16.0


def tiers(root):
    pipe, ct = _cfg(root)
    out = []
    for t in ct["tiers"]:
        if t.get("status") == "retired" or t["memory_gb"] > 16:
            continue
        out.append((t["id"], t["class"], _usable(t, pipe["fit_fallback"])))
    return out


def load(atlas, root):
    """Per edge text model: files with (format, quant_method, bits, disk), KV per 4k tokens, native window,
    original's scores. Hand-resolved leaderboard rows (no files) are skipped; their scores attach elsewhere."""
    pipe, _ = _cfg(root)
    oh = pipe["memory_model"]["overhead_gb"]["text"]
    models = {}
    for r in atlas["records"]:
        if r.get("area") != "text" or r.get("role") != "edge" or r.get("hand_resolved"):
            continue
        m = models.setdefault(r["model_id"], {"files": [], "kv": [], "ctx": None, "norm": {}, "raw": {},
                                              "family": r.get("family") or "", "params": r.get("params_total")})
        mm, dk = r.get("min_mem_gb"), r.get("disk_gb")
        if mm is not None and dk is not None:
            m["kv"].append(max(0.0, mm - dk - oh))
        if r.get("context_length"):
            m["ctx"] = max(m["ctx"] or 0, int(r["context_length"]))
        m["files"].append({"id": r["id"], "fmt": r.get("format"), "qm": r.get("quant_method"), "bits": _bits(r),
                           "disk": dk, "cf": r.get("compute_fit") or {}})
        if r.get("quant_method") == "none":
            for k, v in (r.get("norm_score") or {}).items():
                if v and v.get("value") is not None and v.get("evidence_level") in SCORED_LEVELS and k.startswith("text."):
                    m["norm"][k] = float(v["value"])
            for k, v in (r.get("raw_scores") or {}).items():
                if k in LC_METRICS and v.get("value") is not None and v.get("evidence_level") in SCORED_LEVELS:
                    m["raw"][k] = float(v["value"]) * (100.0 if v.get("unit") == "fraction" else 1.0)
    for m in models.values():
        m["kv4k"] = statistics.median(m["kv"]) if m["kv"] else None
        m["nonfull"] = any(p in m["family"].lower() for p in NONFULL)
    for mid, m in models.items():
        m["nonfull"] = m["nonfull"] or any(p in mid.lower() for p in NONFULL)
    return models, oh


def need_gb(f, kv4k, oh, ctx, kv_bytes=2):
    if f["disk"] is None or kv4k is None:
        return None
    return f["disk"] + oh + kv4k * (ctx / 4096) * (kv_bytes / 2) + max(0, ctx - 4096) * UBATCH * 2 / 1e9


def fits(models, oh, tier_list, pipe, ctx, kv_bytes=2, window=True):
    """{tier: set(model_id)} of edge text models with a file that fits at this context."""
    fmt_ok, gpu_only = pipe["format_support"], set(pipe["gpu_only_quant"])
    cuda = set(pipe.get("cuda_classes") or ["gpu", "gpu_node"])
    out = {t: set() for t, _, _ in tier_list}
    for mid, m in models.items():
        if window and ctx > 4096 and (m["ctx"] or 0) < NATIVE_MIN[ctx]:
            continue
        for t, cls, usable in tier_list:
            ok_orig = False
            cands = []
            for f in m["files"]:
                if f["fmt"] not in fmt_ok.get(cls, []) or (f["qm"] in gpu_only and cls not in cuda) \
                        or (f["fmt"] == "mlx" and cls != "apple"):
                    continue
                n = need_gb(f, m["kv4k"], oh, ctx, kv_bytes)
                ok = n is not None and n <= usable
                if f["qm"] == "none" and ok:
                    ok_orig = True
                cands.append((f, ok))
            if any(ok and f["bits"] >= MIN_FIT_BITS and (f["qm"] != "torch_dynamic" or ok_orig) for f, ok in cands):
                out[t].add(mid)
    return out


def best(models, fit_set, key, raw=False):
    pool = [(m["raw" if raw else "norm"][key], mid) for mid, m in models.items()
            if mid in fit_set and key in m["raw" if raw else "norm"]]
    return max(pool) if pool else (None, None)


def short(mid):
    return mid.split("/")[-1]


def compute(atlas, root):
    pipe, _ = _cfg(root)
    models, oh = load(atlas, root)
    tl = tiers(root)
    F = {(c, kb): fits(models, oh, tl, pipe, c, kb) for c in CTXS for kb in (2, 1)}
    F_nowin = {c: fits(models, oh, tl, pipe, c, 2, window=False) for c in CTXS}
    tasks = sorted({k for m in models.values() for k in m["norm"]} - PROXY_TASKS)
    return models, oh, tl, F, F_nowin, tasks


def check_baseline(models, tl, F):
    """Disagreements between our 4k recompute and the snapshot's compute_fit (should be ~0)."""
    feas = {"fits", "tight"}
    dis = 0
    for t, _, _ in tl:
        snap = {mid for mid, m in models.items()
                if any(f["cf"].get(t) in feas and f["bits"] >= MIN_FIT_BITS and f["qm"] != "torch_dynamic"
                       for f in m["files"])}
        dis += len(snap ^ F[(4096, 2)][t])
    return dis


def run(atlas, subs, nums, out, plt, st, save, root):
    root = Path(root)
    models, oh, tl, F, F_nowin, tasks = compute(atlas, root)
    tid = [t for t, _, _ in tl]
    scored = {mid for mid, m in models.items() if m["norm"]}
    nums.set("x.lc.models", len(models), "{:,}")
    nums.set("x.lc.kvknown", sum(1 for m in models.values() if m["kv4k"] is not None), "{:,}")
    nums.set("x.lc.kvknown.pct", 100 * sum(1 for m in models.values() if m["kv4k"] is not None) / max(1, len(models)))
    nums.set("x.lc.baseline.diff", check_baseline(models, tl, F), "{:,}")
    nums.set("x.lc.tiers", len(tl))
    win = {c: sum(1 for m in models.values() if (m["ctx"] or 0) >= NATIVE_MIN[c]) for c in CTXS}
    for c in CTXS[1:]:
        nums.set(f"x.lc.win.{CTX_LABEL[c]}", win[c], "{:,}")
        nums.set(f"x.lc.win.{CTX_LABEL[c]}.pct", 100 * win[c] / max(1, len(models)))
    kvs = [m["kv4k"] for m in models.values() if m["kv4k"] is not None and m["kv4k"] > 0]
    for c in CTXS[1:]:
        g = [k * c / 4096 for k in kvs]
        nums.set(f"x.lc.kv.{CTX_LABEL[c]}.median", statistics.median(g), "{:.1f}")
    host = "cpu_4c_16g"
    # rope-scaled windows: drop the native-window requirement (memory only) on the host tier
    for c in CTXS[1:]:
        L = CTX_LABEL[c]
        nums.set(f"x.lc.host.{L}.nowin", len(F_nowin[c][host]), "{:,}")
    # per tier counts
    rows = []
    for t, cls, usable in tl:
        n = {c: len(F[(c, 2)][t]) for c in CTXS}
        nq = {c: len(F[(c, 1)][t]) for c in CTXS}
        ns = {c: len(F[(c, 2)][t] & scored) for c in CTXS}
        rows.append((t, usable, n, nq, ns))
        for c in CTXS:
            L = CTX_LABEL[c]
            nums.set(f"x.lc.{t}.{L}.n", n[c], "{:,}")
            nums.set(f"x.lc.{t}.{L}.q8", nq[c], "{:,}")
            nums.set(f"x.lc.{t}.{L}.scored", ns[c], "{:,}")
            if c > 4096:
                nums.set(f"x.lc.{t}.{L}.pct", 100 * n[c] / max(1, n[4096]))
    for c in CTXS[1:]:
        L = CTX_LABEL[c]
        pcts = [100 * r[2][c] / max(1, r[2][4096]) for r in rows]
        nums.set(f"x.lc.{L}.pct.min", min(pcts)); nums.set(f"x.lc.{L}.pct.max", max(pcts))
        nums.set(f"x.lc.{L}.pct.median", statistics.median(pcts))
        zero = [t for t in tid if not F[(c, 2)][t]]
        nums.set(f"x.lc.{L}.zero", len(zero))
        zs = [t for t in tid if not (F[(c, 2)][t] & scored)]
        nums.set(f"x.lc.{L}.zeroscored", len(zs))
        q8gain = [100 * (r[3][c] - r[2][c]) / max(1, r[2][c]) for r in rows if r[2][c]]
        if q8gain:
            nums.set(f"x.lc.{L}.q8gain.median", statistics.median(q8gain))
    # best model per tier x task, and on the long-context metrics
    cells = []   # (tier, task, ctx, score, model)
    for t in tid:
        for k in tasks:
            for c in CTXS:
                s, mid = best(models, F[(c, 2)][t], k)
                cells.append((t, k, c, s, mid))
    lookup = {(t, k, c): (s, mid) for t, k, c, s, mid in cells}
    for t in tid:
        for k in tasks:
            for c in CTXS:
                s, mid = lookup[(t, k, c)]
                if s is not None:
                    nums.set(f"x.lc.{t}.{CTX_LABEL[c]}.{k.split('.')[-1]}", s, "{:.0f}")
                    nums.set(f"x.lc.{t}.{CTX_LABEL[c]}.{k.split('.')[-1]}.model", short(mid))
    for c in CTXS[1:]:
        L = CTX_LABEL[c]
        pairs = [(lookup[(t, k, 4096)], lookup[(t, k, c)]) for t in tid for k in tasks if lookup[(t, k, 4096)][0] is not None]
        nums.set(f"x.lc.cells.n", len(pairs))
        changed = [p for p in pairs if p[1][1] != p[0][1]]
        lost = [p for p in pairs if p[1][0] is None]
        drops = [p[0][0] - p[1][0] for p in pairs if p[1][0] is not None]
        nums.set(f"x.lc.{L}.changed", len(changed)); nums.set(f"x.lc.{L}.lost", len(lost))
        nums.set(f"x.lc.{L}.changed.pct", 100 * len(changed) / max(1, len(pairs)))
        if drops:
            nums.set(f"x.lc.{L}.drop.median", statistics.median(drops), "{:.1f}")
            nums.set(f"x.lc.{L}.drop.max", max(drops), "{:.0f}")
            nums.set(f"x.lc.{L}.drop.n0", sum(1 for d in drops if d <= 0.05))
    nums.set("x.lc.tasks", len(tasks))
    # margin of the host tier's 128k long-context pick: its smallest fitting file of >= 3.5 bits
    usable = {t: u for t, _, u in tl}
    s, mid = lookup.get((host, "text.long_context", 131072), (None, None))
    if mid:
        m = models[mid]
        for kb, tag in ((2, ""), (1, ".q8")):
            ok = sorted((need_gb(f, m["kv4k"], oh, 131072, kb), f["id"]) for f in m["files"]
                        if f["bits"] >= MIN_FIT_BITS and f["fmt"] == "gguf"
                        and (need_gb(f, m["kv4k"], oh, 131072, kb) or 99) <= usable[host])
            if ok:
                big = max(ok)   # the largest (highest-precision) file that still fits
                nums.set(f"x.lc.host.lcpick.need{tag}", big[0], "{:.1f}")
                nums.set(f"x.lc.host.lcpick.file{tag}", big[1].split("::gguf-")[-1].upper())
        nums.set("x.lc.host.lcpick.kv128", m["kv4k"] * 32, "{:.1f}")
        nums.set("x.lc.host.usable", usable[host], "{:.0f}")
    lc = {}
    for met in LC_METRICS:
        lc[met] = {}
        n = sum(1 for m in models.values() if met in m["raw"])
        nums.set(f"x.lc.{met}.nmodels", n)
        for t in tid:
            for c in CTXS:
                lc[met][(t, c)] = best(models, F[(c, 2)][t], met, raw=True)
        for c in CTXS:
            s, mid = lc[met][(host, c)]
            if s is not None:
                nums.set(f"x.lc.{met}.host.{CTX_LABEL[c]}", s, "{:.1f}")
                nums.set(f"x.lc.{met}.host.{CTX_LABEL[c]}.model", short(mid))
        same = sum(1 for t in tid if lc[met][(t, 4096)][1] is not None and lc[met][(t, 131072)][1] == lc[met][(t, 4096)][1])
        had = sum(1 for t in tid if lc[met][(t, 4096)][1] is not None)
        nums.set(f"x.lc.{met}.same128", same); nums.set(f"x.lc.{met}.had", had)
        nums.set(f"x.lc.{met}.tiers128", sum(1 for t in tid if lc[met][(t, 131072)][1] is not None))
        nums.set(f"x.lc.{met}.tiers32", sum(1 for t in tid if lc[met][(t, 32768)][1] is not None))
    # how many best picks at 32k/128k are in families with sliding-window/hybrid layers
    picks = {mid for t, k, c, s, mid in cells if mid and c > 4096}
    nums.set("x.lc.picks.nonfull", sum(1 for p in picks if models[p]["nonfull"]))
    nums.set("x.lc.picks.n", len(picks))
    nums.set("x.lc.nonfull.models", sum(1 for m in models.values() if m["nonfull"]), "{:,}")
    table(models, tl, tasks, lookup, lc, Path(out) / "tab_x_longctx.tex")
    fig = plt.figure(figsize=(st.FULL, 3.3), layout="constrained")
    draw(fig, st, rows, tl, tasks, lookup, lc, subs)
    save(fig, "fig_x_longctx")
    return rows, lookup, lc


def _task_label(k, subs):
    s = next((s for s in subs if s["id"] == k), None)
    name = (s or {}).get("name") or k.split(".")[-1].replace("_", " ")
    return name[0].upper() + name[1:]


def _tier_label(t):
    import figures
    return figures.short_tier(t) + ("" if t == "cpu_4c_16g" else " est.")


TASK_SHORT = {"text.chat": "Chat", "text.coding": "Coding", "text.long_context": "Long ctx.", "text.reasoning": "Reasoning"}


def draw(fig, st, rows, tl, tasks, lookup, lc, subs):
    import numpy as np
    from matplotlib.colors import LinearSegmentedColormap
    ax = fig.subplots(1, 3, gridspec_kw={"width_ratios": [1.0, 1.45, 0.95]})
    tid = [r[0] for r in rows]
    y = np.arange(len(rows))
    # A: models that fit per tier at 4k / 32k / 128k (16-bit cache); tick = 128k with an 8-bit cache
    shades = {4096: st.GRAY_LIGHT, 32768: st.RED_LIGHT, 131072: st.RED_DARK}
    h = 0.27
    for i, c in enumerate(CTXS):
        ax[0].barh(y + (i - 1) * h, [r[2][c] for r in rows], height=h, color=shades[c], label=CTX_LABEL[c], zorder=2)
    ax[0].scatter([r[3][131072] for r in rows], y + h, marker="|", s=30, color="black", linewidths=1.0, zorder=3,
                  label="128k, 8-bit cache")
    ax[0].set_yticks(y, [_tier_label(t) for t in tid], fontsize=st.TICK - 1.5)
    ax[0].set_ylim(len(y) - 0.5, -0.5)
    ax[0].tick_params(axis="y", length=0)
    ax[0].set_xlabel("Text models that fit")
    ax[0].set_xticks([0, 500, 1000], ["0", "500", "1,000"])
    ax[0].legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=2, fontsize=st.TICK - 2, handlelength=1.0,
                 frameon=False, borderaxespad=0.1, columnspacing=0.6, handletextpad=0.3)
    # B: points lost by the best scored model that fits, 32k and 128k vs 4k, per tier x task
    cols = [(k, c) for k in tasks for c in CTXS[1:]]
    mat = np.full((len(tid), len(cols)), np.nan)
    for i, t in enumerate(tid):
        for j, (k, c) in enumerate(cols):
            s0, m0 = lookup[(t, k, 4096)]
            s1, m1 = lookup[(t, k, c)]
            if s0 is None:
                txt, col = "\u2013", st.GRAY
            elif s1 is None:
                txt, col = "none", "white"
                mat[i, j] = 100
            else:
                d = s0 - s1
                mat[i, j] = d
                txt = (f"{d:.0f}" if d >= 0.5 else "0") + ("" if m1 == m0 else "*")
                col = "white" if d > 45 else st.INK
            ax[1].text(j, i, txt, ha="center", va="center", fontsize=st.TICK - 2.5, color=col)
    cmap = LinearSegmentedColormap.from_list("lost", [st.GRAY_BG, st.RED_LIGHT, st.RED, st.RED_DARK])
    cmap.set_bad("white")
    ax[1].imshow(np.ma.masked_invalid(mat), cmap=cmap, vmin=0, vmax=100, aspect="auto")
    ax[1].set_xticks(range(len(cols)), [CTX_LABEL[c] for _, c in cols], fontsize=st.TICK - 2)
    for j in range(0, len(cols), 2):
        ax[1].text(j + 0.5, -0.75, TASK_SHORT.get(cols[j][0], cols[j][0]), ha="center", va="bottom",
                   fontsize=st.TICK - 1.5, color=st.INK)
        if j:
            ax[1].axvline(j - 0.5, color="white", lw=2.0)
    ax[1].set_yticks(y, [""] * len(y))
    ax[1].tick_params(length=0)
    for sp in ax[1].spines.values():
        sp.set_visible(False)
    ax[1].set_xlabel("Points lost vs. 4k")
    # C: best long-context benchmark score among models that fit, at the 4k budget and at 128k
    mk = {"ruler_128k": "o", "longbench_v2": "s"}
    col = {"ruler_128k": st.RED, "longbench_v2": st.BLUE}
    off = {"ruler_128k": -0.17, "longbench_v2": 0.17}
    for met in LC_METRICS:
        for c, fill in ((4096, False), (131072, True)):
            pts = [(lc[met][(t, c)][0], i + off[met]) for i, t in enumerate(tid) if lc[met][(t, c)][0] is not None]
            if pts:
                ax[2].scatter([p[0] for p in pts], [p[1] for p in pts], marker=mk[met], s=20, zorder=3,
                              linewidths=1.0, facecolors=col[met] if fill else "white", edgecolors=col[met],
                              label=f"{METRIC_LABEL[met].split(' ')[0]}, {CTX_LABEL[c]} fit")
        for i, t in enumerate(tid):
            a, b = lc[met][(t, 4096)][0], lc[met][(t, 131072)][0]
            if a is not None and b is not None and a != b:
                ax[2].plot([a, b], [i + off[met]] * 2, color=col[met], lw=0.8, zorder=2)
    ax[2].set_yticks(y, [""] * len(y))
    ax[2].set_ylim(len(y) - 0.5, -0.5)
    ax[2].tick_params(axis="y", length=0)
    ax[2].set_xlim(0, 100)
    ax[2].set_xlabel("Best score that fits (%)")
    ax[2].legend(loc="lower right", bbox_to_anchor=(1.04, 1.0), ncol=2, fontsize=st.TICK - 2.5, frameon=False,
                 handletextpad=0.1, borderaxespad=0.1, labelspacing=0.2, columnspacing=0.4)
    ax[2].grid(axis="x", color=st.GRAY_BG, lw=0.6, zorder=0)
    st.panel_labels(list(ax))


def table(models, tl, tasks, lookup, lc, path):
    """Host tier and the 8 GB CPU tier: best model per task (and long-context metric) at 4k / 32k / 128k."""
    def esc(s):
        return str(s).replace("_", r"\_")
    keep = [t for t in ("cpu_4c_8g", "cpu_4c_16g", "gpu_16g") if t in {x[0] for x in tl}]
    body = []
    for t in keep:
        import figures
        body.append(r"\multicolumn{4}{@{}l}{\textit{" + figures.short_tier(t) + "}} \\\\")
        for k in tasks:
            cells = []
            for c in CTXS:
                s, mid = lookup[(t, k, c)]
                cells.append("--" if s is None else f"{esc(short(mid))} ({s:.0f})")
            body.append(f"\\quad {esc(k.split('.')[-1].replace('_', ' '))} & " + " & ".join(cells) + r" \\")
        for met in LC_METRICS:
            cells = []
            for c in CTXS:
                s, mid = lc[met][(t, c)]
                cells.append("--" if s is None else f"{esc(short(mid))} ({s:.1f})")
            body.append(f"\\quad {METRIC_LABEL[met]} & " + " & ".join(cells) + r" \\")
    path.write_text("\n".join([
        "% Generated by paper/longctx.py. Do not edit.",
        r"\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{0.27\linewidth}>{\raggedright\arraybackslash}p{0.27\linewidth}>{\raggedright\arraybackslash}p{0.27\linewidth}@{}}",
        r"\toprule", r"Task / metric & 4k & 32k & 128k \\", r"\midrule", *body, r"\bottomrule", r"\end{tabular}"]) + "\n")
