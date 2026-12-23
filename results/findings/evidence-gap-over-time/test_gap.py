"""Small cases with known answers. Run: python3 test_gap.py"""
import gap as G
import ledger as L
import track as T


def m(i, rel, *scores, org="o"):
    return dict(id=f"{org}/{i}", org=org, area="text", task="text.chat", rel=rel, scores=[dict(metric="x", source="s", lo=a, hi=b, as_of=None, norm=True) for a, b in scores])


def test_equal_wait():
    snap = 1000
    ms = [m("a", 0, (10, 10)), m("b", 0, (0, 1000)), m("c", 0), m("young", 950, (960, 960)), m("late", 0, (400, 400))]
    q, lo, hi = G.in_time(ms, 6, snap)
    assert len(q) == 4                                  # a model younger than the wait does not count, even if scored
    assert (lo.sum(), hi.sum()) == (1, 2)               # an undated score is possible, not certain; a late one is neither


def test_interval():
    r, s = G.day("2025-01-01"), G.day("2026-12-11")
    assert G.interval("ifeval", "2025-02-01", r, s) == (G.day("2025-02-01"),) * 2
    assert G.interval("mteb_mean", None, r, s) == (r, s)
    assert G.interval("ifeval", None, r, s) == (r, s)
    assert G.interval("mmmu_val", "2025-09-17", r, s) == (r, G.day("2025-09-17"))


def test_verdict():
    a, b = dict(n=50, high_n=20, ci_low=30, ci_high=50), dict(n=50, high_n=2, ci_low=0, ci_high=8)
    assert (G.verdict(a, b), G.verdict(b, a), G.verdict(a, a)) == ("falling", "rising", "not resolved")
    assert G.verdict(a, dict(b, n=10)) == "too few"


def st(day, small, reader="r", kind="weekly", src=(("s", "x"),)):
    return dict(generated=day, reader=reader, kind=kind, sources=[list(x) for x in src], small={k: dict(area="text", task="t", rel=r, scores=[["x", "s", d, True]] if y else []) for k, (r, y, d) in small.items()})


def test_split():
    a = st("2026-12-01", {"old": ("2025-01-01", 1, None), "u1": ("2025-01-01", 0, None), "u2": ("2025-01-01", 0, None), "gone": ("2025-01-01", 1, None)})
    b = st("2026-12-08", {"old": ("2025-01-01", 0, None), "u1": ("2025-01-01", 1, None), "u2": ("2025-01-01", 1, "2025-06-01"), "add": ("2025-01-01", 1, None), "fresh": ("2026-12-05", 1, None)})
    F = {("s", "x")}
    r = T.split(a, b, F, same_reader=True)
    assert r["counts"] == dict(new=2, caught_up=2, either=0) and r["withdrawn"] == 1     # u2's score is dated before the last build
    assert T.split(a, b, F)["counts"] == dict(new=1, caught_up=2, either=1)              # reader may have changed: u1 is unclear
    assert abs(sum(r["parts"].values()) - (r["after"] - r["before"])) < 1e-9


def test_pairs():
    n, y = ("2025-01-01", 0, None), ("2025-01-01", 1, None)
    k = ("2025-01-01", 1, None)
    d = lambda i, x, **kw: st(f"2026-12-{i:02d}", {"m": x, "k": k}, **kw)
    assert L.pairs([d(1, n), d(4, n, kind="daily"), d(8, y)])["m"]["s"] == ["2026-12-01", "2026-12-08"]   # daily builds are not readings
    assert L.pairs([d(1, n), d(8, y, reader="q")])["m"]["s"] == [None, "2026-12-08"]                      # the reading code changed
    assert L.pairs([d(1, y), d(8, n), d(15, y)])["m"]["s"] == [None, "2026-12-01"]                        # an outage does not redate a score


if __name__ == "__main__":
    for f in (test_equal_wait, test_interval, test_verdict, test_split, test_pairs):
        f()
    print("tests pass")
