# Atlas growth record

Generated 2027-01-02 20:57 UTC by `tools/growth_stats.py` (workflow `growth-stats`). Counts come from `docs/reports/coverage.json` at each commit on main; live updates from the automated pull requests.

## Catalog at milestones

| milestone | date | models | edge | reference | records (incl. quantized variants) | edge with MEASURED speed | edge with MEASURED quality |
|---|---|---:|---:|---:|---:|---:|---:|
| site live | 2026-12-01 | 4,633 | 3,708 | 925 | 13,661 | 11 | 36 |
| first monthly snapshot (2026-12) | 2026-12-11 | 5,225 | 4,077 | 1,148 | 16,965 | 1,847 | 160 |
| public announcement | 2026-12-14 | 5,314 | 4,119 | 1,195 | 17,125 | 1,849 | 160 |
| now | 2027-01-01 | 6,641 | 4,775 | 1,866 | 19,965 | 1,991 | 166 |

## Daily live updates

54 scheduled or manual refresh runs on main; 30 merged an update, 11 were superseded by the next run (it starts from the same base and redoes the same models), 10 found nothing new.

| merged (UTC) | PR | records admitted | edge added | edge before → after | reference before → after | speed rows measured |
|---|---:|---:|---:|---|---|---:|
| 2026-12-11 00:25 | #84 | 25 | 6 | 3,608 → 3,614 | 1,068 → 1,086 | 8 |
| 2026-12-12 03:02 | #87 | 25 | 11 | 4,077 → 4,088 | 1,148 → 1,160 | 13 |
| 2026-12-12 13:23 | #88 | 25 | 6 | 4,088 → 4,094 | 1,160 → 1,176 | 2 |
| 2026-12-13 01:25 | #89 | 25 | 13 | 4,094 → 4,107 | 1,176 → 1,185 | 2 |
| 2026-12-14 01:42 | #95 | 25 | 12 | 4,107 → 4,119 | 1,185 → 1,195 | 0 |
| 2026-12-15 19:28 | #109 | 25 | 13 | 4,119 → 4,132 | 1,195 → 1,203 | 19 |
| 2026-12-16 07:49 | #110 | 25 | 12 | 4,132 → 4,144 | 1,203 → 1,210 | 12 |
| 2026-12-16 15:35 | #111 | 25 | 9 | 4,144 → 4,153 | 1,210 → 1,220 | 10 |
| 2026-12-16 22:27 | #113 | 25 | 14 | 4,153 → 4,167 | 1,220 → 1,225 | 8 |
| 2026-12-17 05:19 | #114 | 25 | 10 | 4,167 → 4,177 | 1,225 → 1,233 | 1 |
| 2026-12-18 09:22 | #121 | 25 | 5 | 4,168 → 4,173 | 1,262 → 1,267 | 3 |
| 2026-12-18 12:54 | #123 | 25 | 2 | 4,173 → 4,175 | 1,267 → 1,275 | 0 |
| 2026-12-21 00:36 | #131 | 25 | 4 | 4,196 → 4,200 | 1,282 → 1,293 | 0 |
| 2026-12-21 19:27 | #132 | 25 | 4 | 4,200 → 4,204 | 1,293 → 1,303 | 2 |
| 2026-12-22 03:56 | #165 | 25 | 8 | 4,204 → 4,212 | 1,303 → 1,308 | 2 |
| 2026-12-23 03:31 | #198 | 116 | 70 | 4,303 → 4,373 | 1,707 → 1,729 | 41 |
| 2026-12-24 00:12 | #206 | 28 | 14 | 4,388 → 4,402 | 1,737 → 1,749 | 1 |
| 2026-12-24 17:52 | #208 | 20 | 13 | 4,402 → 4,415 | 1,749 → 1,756 | 12 |
| 2026-12-25 01:16 | #210 | 7 | 3 | 4,415 → 4,418 | 1,756 → 1,760 | 4 |
| 2026-12-26 22:43 | #214 | 45 | 32 | 4,460 → 4,492 | 1,771 → 1,780 | 8 |
| 2026-12-27 17:48 | #216 | 118 | 97 | 4,492 → 4,589 | 1,780 → 1,802 | 33 |
| 2026-12-28 03:17 | #217 | 104 | 76 | 4,589 → 4,665 | 1,802 → 1,821 | 14 |
| 2026-12-28 17:26 | #218 | 52 | 34 | 4,665 → 4,699 | 1,821 → 1,839 | 13 |
| 2026-12-29 02:19 | #219 | 9 | 8 | 4,699 → 4,707 | 1,839 → 1,840 | 4 |
| 2026-12-29 15:38 | #220 | 13 | 10 | 4,707 → 4,717 | 1,840 → 1,842 | 2 |
| 2026-12-30 00:04 | #221 | 5 | 2 | 4,717 → 4,719 | 1,842 → 1,844 | 0 |
| 2026-12-30 15:04 | #222 | 26 | 16 | 4,719 → 4,735 | 1,844 → 1,854 | 16 |
| 2026-12-31 00:21 | #223 | 11 | 5 | 4,735 → 4,740 | 1,854 → 1,860 | 2 |
| 2026-12-31 15:09 | #224 | 9 | 5 | 4,740 → 4,745 | 1,860 → 1,864 | 8 |
| 2027-01-01 00:08 | #227 | 34 | 30 | 4,745 → 4,775 | 1,864 → 1,866 | 11 |

Live updates added 544 edge and 282 reference models in total.

## Engagement

- Repository page views, 2026-12-02 to 2027-01-01: 69 (sum of daily counts).
- Git clones, 2026-12-02 to 2027-01-01: 19,283 (sum of daily counts).
- Site visits (GoatCounter), 2026-12-13 to 2027-01-02: 70.
- Stars 1, forks 0, watchers 0 on 2027-01-02.

Clones include the project's own GitHub Actions checkouts (every workflow job clones the repository), so they measure activity, not people. Views count github.com pages only; site visits are counted separately by GoatCounter from its start date.

Collection status: traffic ok; site visits skipped: GoatCounter /stats/total answered 404: b'{"error":"not found"}'.
