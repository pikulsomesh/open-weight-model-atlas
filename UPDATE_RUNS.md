# Every update run of the atlas

27 finished runs on main from 2026-12-10 to 2026-12-22: 15 published, 12 not published. Data was published on 11 days.

Daily runs add new models; weekly runs rebuild everything. Changes merged by hand are in atlas_builds.csv, not here. Full logs: run_logs/. Written by tools/run_history.py.

| Started (UTC) | Kind | Trigger | Tried | New in its build | Still waiting | Outcome | Why | Run | Pull request |
|---|---|---|---:|---:|---:|---|---|---|---|
| 2026-12-22 11:36 | daily | by hand or watchdog |  |  |  | not published | the run was cancelled; Cancelled on purpose: the corrected data of PR 183 had reached main, so its result would have been dropped. | 51047425859 |  |
| 2026-12-22 00:59 | daily | schedule |  |  |  | published |  | 50940360910 | #165 |
| 2026-12-21 16:04 | daily | schedule |  |  |  | published |  | 50841536952 | #132 |
| 2026-12-20 21:55 | daily | schedule |  |  |  | published |  | 50685143760 | #131 |
| 2026-12-20 12:47 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50627150999 | #130 |
| 2026-12-19 21:41 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50543227648 | #128 |
| 2026-12-19 12:42 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50488740903 | #127 |
| 2026-12-18 22:26 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50401462730 | #126 |
| 2026-12-18 13:16 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50303074607 | #125 |
| 2026-12-18 10:07 | daily | by hand or watchdog |  |  |  | published |  | 50272800863 | #123 |
| 2026-12-18 05:34 | daily | by hand or watchdog |  |  |  | published |  | 50233298834 | #121 |
| 2026-12-17 22:29 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50173245087 | #118 |
| 2026-12-17 13:42 | daily | schedule |  |  |  | not published | Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50066732388 | #115 |
| 2026-12-17 00:37 | daily | schedule |  |  |  | published |  | 49942982580 | #114 |
| 2026-12-16 17:31 | daily | schedule |  |  |  | published |  | 49860125096 | #113 |
| 2026-12-16 08:50 | daily | schedule |  |  |  | published |  | 49757265622 | #111 |
| 2026-12-16 02:36 | daily | schedule |  |  |  | published |  | 49702935451 | #110 |
| 2026-12-15 14:26 | daily | schedule |  |  |  | published |  | 49562809911 | #109 |
| 2026-12-15 02:34 | daily | schedule |  |  |  | not published | Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49447848785 | #106 |
| 2026-12-14 08:17 | daily | schedule |  |  |  | not published | Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49242726574 | #100 |
| 2026-12-13 22:10 | daily | schedule |  |  |  | published |  | 49170685099 | #95 |
| 2026-12-13 07:44 | daily | schedule |  |  |  | not published | Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49083382804 | #90 |
| 2026-12-12 22:40 | daily | schedule |  |  |  | published |  | 49035676807 | #89 |
| 2026-12-12 09:55 | daily | schedule |  |  |  | published |  | 48960339261 | #88 |
| 2026-12-11 23:52 | daily | schedule |  |  |  | published |  | 48901428567 | #87 |
| 2026-12-10 23:27 | daily | schedule |  |  |  | not published | Likely cause: the run had started from an older version of main. Fixed in PR 157. | 48672499554 | #86 |
| 2026-12-10 21:02 | daily | by hand or watchdog |  |  |  | published |  | 48646838323 | #84 |
