"""The NMI paper's fit and credit rules, for code outside paper-nmi/reach_bounds.py.

reach_bounds.py defines the rules (its docstring has the full text); this module exposes them as an oracle that the
data-paper build (paper-dmlr/dmlr_figures.py --nmi-rules) uses to redraw the display items that would otherwise use
the catalog's default rule:

  * long-context metrics (RULER 128k, LongBench v2) are fitted at the benchmark's 131,072-token context;
  * a GGUF file (language backbone only) is not credited on speech, audio, video, any-to-any or image-generation
    metrics, and is credited on image-input metrics only with its missing vision encoder added;
  * a model whose record omits its text encoder (Wan2.1-T2V-1.3B) takes its Diffusers record's memory need;
  * the arena is reported as the expected win rate 100/(1+10^(-d/400)) (reach_bounds.Engine rows);
  * picks exclude safety-flagged models (paper-nmi/safety_flags.py; applied by the caller);
  * known snapshot defects are corrected as in reach_bounds.py: a file of more than 33 bits per weight has an
    undeterminable memory need, and an unlinked first-party fp8/nvfp4 repository counts as a file of its original.

Inputs are those of reach_bounds.py: the released snapshot with self-reported and chat-template-off scores dropped,
the load rule for load-time int8 variants, and the eligible hand-resolved leaderboard rows."""
from datetime import date
from pathlib import Path

import reach_bounds as RB

TIER = RB.TIER
FEASIBLE = RB.FEASIBLE


class Rules:
    def __init__(self, snapshot, tiers=(RB.TIER,)):
        atlas, _ = RB.load(snapshot)
        self.subs = RB.taxonomy()
        RB.hand_resolution(atlas, self.subs)
        self.snap = date.fromisoformat(str(atlas.get("generated_at", ""))[:10])
        self.atlas = atlas
        self.sc = RB.scen()                       # cap rule, every correction on
        self.E = {t: RB.Engine(atlas, self.subs, self.snap, tier=t) for t in dict.fromkeys((RB.TIER, *tiers))}
        self.sub = {s["id"]: s for s in self.subs}

    def engine(self, tier=RB.TIER):
        if tier not in self.E:
            self.E[tier] = RB.Engine(self.atlas, self.subs, self.snap, tier=tier)
        return self.E[tier]

    def rows(self):
        """Per primary metric on the 16 GB CPU tier under the <=10B cap: reach_bounds.Engine rows (lo, up, up_rng,
        top, bl, bu, pts with per-model 'lo' / 'up' credit; arena lo / up as expected win rate, percent)."""
        return self.E[RB.TIER].run(self.sc)

    def _met(self, sid, metric):
        return {"area": self.sub[sid]["area"] if sid in self.sub else sid.split(".")[0], "m": {"id": metric or ""}}

    def file_statuses(self, mid, sid, metric=None, tier=RB.TIER):
        """[(file dict, status, reason)] for the model's own files (no extrapolated files) on this task and tier.
        file dict: id, orig, bits, qm, fmt, disk, mem, need (the memory need the status rests on)."""
        E = self.engine(tier)
        fl = [f for f in E.model_files(mid, self.sc) if not f["synth"]]   # own files + linked precision variants
        met = self._met(sid, metric)
        return [(f, *E.file_status(f, fl, met, self.sc, mid)) for f in fl]

    def credit(self, mid, sid, metric=None, tier=RB.TIER):
        """(lower, upper): the model's original file fits and can do the task; any of its files of >= 3.5 bits fits
        and can do the task (a load-time int8 variant only where its original fits)."""
        st = self.file_statuses(mid, sid, metric, tier)
        orig_ok = any(f["orig"] and s in FEASIBLE for f, s, _ in st)
        up = any(s in FEASIBLE and (f["qm"] != "torch_dynamic" or orig_ok) for f, s, _ in st)
        return orig_ok, up

    def credit_sub(self, mid, sid, tier=RB.TIER):
        """Upper-bound credit on a task: on any of its primary metrics (the rules differ only by area and, for long
        context, by metric; both long-context metrics share one rule)."""
        ms = [m["id"] for m in (self.sub.get(sid) or {}).get("primary_metrics") or []] or [None]
        return any(self.credit(mid, sid, m, tier)[1] for m in ms)


def default_snapshot():
    return Path(__file__).resolve().parent.parent / "snapshots/2026-12.2/atlas-2026-12.2.json"
