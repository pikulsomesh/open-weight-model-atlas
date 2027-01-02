# Every update run of the atlas

54 finished runs on main from 2026-12-10 to 2027-01-02: 32 published, 13 not published, 8 not started, 1 waiting for review. Data was published on 19 days.

Daily runs add new models; weekly runs rebuild everything. Changes merged by hand are in atlas_builds.csv, not here. Full logs: run_logs/. Written by tools/run_history.py.

| Started (UTC) | Kind | Trigger | Tried | New in its build | Still waiting | Outcome | Why | Run | Pull request |
|---|---|---|---:|---:|---:|---|---|---|---|
| 2027-01-02 13:59 | daily | schedule |  |  |  | not started | a full rebuild is running (run 53295342510) | 53307287728 |  |
| 2027-01-02 12:09 | weekly | schedule |  |  |  | waiting for review | the weekly check asked for a person: 2 published models are missing without a confirmed reason (Momix-44/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated, inclusionAI/Duo-1.2-causal-base); speech.asr loses 27 of 94 scores | 53295342510 | #232 |
| 2027-01-02 00:11 | daily | schedule |  |  |  | not started | the weekly rebuild is due and will pick up the same models | 53221162765 |  |
| 2027-01-01 15:18 | daily | schedule |  |  |  | not started | the weekly rebuild is due and will pick up the same models | 53157687905 |  |
| 2026-12-31 23:53 | daily | schedule | 34 | 32 | 0 | published |  | 53058323847 | #227 |
| 2026-12-31 14:51 | daily | schedule | 9 | 9 | 0 | published |  | 52985208402 | #224 |
| 2026-12-31 00:02 | daily | schedule | 11 | 11 | 0 | published |  | 52866937354 | #223 |
| 2026-12-30 14:39 | daily | schedule | 26 | 26 | 0 | published |  | 52772112760 | #222 |
| 2026-12-29 23:55 | daily | schedule | 5 | 4 | 0 | published |  | 52641039102 | #221 |
| 2026-12-29 15:23 | daily | schedule | 13 | 12 | 0 | published |  | 52551637395 | #220 |
| 2026-12-29 02:04 | daily | schedule | 9 | 9 | 0 | published |  | 52430217443 | #219 |
| 2026-12-28 17:11 | daily | schedule | 52 | 52 | 0 | published |  | 52344647614 | #218 |
| 2026-12-27 22:39 | daily | schedule | 104 | 95 | 0 | published |  | 52182555880 | #217 |
| 2026-12-27 13:53 | daily | schedule | 118 | 114 | 0 | published |  | 52118597895 | #216 |
| 2026-12-26 22:26 | daily | schedule | 45 | 41 | 0 | published |  | 52017979333 | #214 |
| 2026-12-26 13:39 | daily | schedule |  |  |  | not started | a full rebuild is running (run 51942312593) | 51955630070 |  |
| 2026-12-26 11:38 | weekly | schedule |  |  |  | published | Published by itself as PR 212. GitHub marks the run as cancelled because one of its speed jobs reached its time limit. | 51942312593 | #212 |
| 2026-12-25 23:12 | daily | schedule |  |  |  | not started | the weekly rebuild is due and will pick up the same models | 51862474400 |  |
| 2026-12-25 14:14 | daily | schedule |  |  |  | not started | the weekly rebuild is due and will pick up the same models | 51798031157 |  |
| 2026-12-24 23:15 | daily | schedule | 7 | 7 | 0 | published |  | 51684645901 | #210 |
| 2026-12-24 14:17 | daily | schedule | 20 | 20 | 0 | published |  | 51602951429 | #208 |
| 2026-12-23 23:30 | daily | schedule | 28 | 26 | 0 | published |  | 51464034478 | #206 |
| 2026-12-23 14:15 | daily | schedule |  |  |  | not started | a full rebuild is running (run 51350929704) | 51353414162 |  |
| 2026-12-23 14:03 | weekly | by hand or watchdog |  |  |  | published | Held for review as planned (first rebuild with the new rules). Reviewed and merged as PR 204. | 51350929704 | #204 |
| 2026-12-23 05:25 | weekly | by hand or watchdog |  |  |  | not published | the weekly check asked for a person: the first weekly rebuild is always reviewed; 5 published models are missing without a confirmed reason (LiquidAI/LFM3-1.7B-DFlash2, LiquidAI/LFM3-1.7B-DSpark, LiquidAI/LFM3-VL-2B-DFlash2); Held for review: a model renamed on the Hub would have been lost. Fixed in PR 202 and replaced by run 51350929704. | 51255988904 | #200 |
| 2026-12-22 23:33 | daily | schedule |  |  |  | not started | the update workflow changed while this run was queued; the next run uses the new version | 51198734105 |  |
| 2026-12-22 14:32 | daily | schedule | 116 | 92 | 0 | published |  | 51083242417 | #198 |
| 2026-12-22 11:36 | daily | by hand or watchdog | 150 |  | 74 | not published | the run was cancelled; Cancelled on purpose: the corrected data of PR 183 had reached main, so its result would have been dropped. | 51047425859 |  |
| 2026-12-22 00:59 | daily | schedule | 25 | 13 | 92 | published |  | 50940360910 | #165 |
| 2026-12-21 16:04 | daily | schedule | 25 | 14 | 93 | published |  | 50841536952 | #132 |
| 2026-12-20 21:55 | daily | schedule | 25 | 15 | 114 | published |  | 50685143760 | #131 |
| 2026-12-20 12:47 | daily | schedule | 25 | 15 | 109 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50627150999 | #130 |
| 2026-12-19 21:41 | daily | schedule | 25 | 13 | 99 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50543227648 | #128 |
| 2026-12-19 12:42 | daily | schedule | 25 | 13 | 96 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50488740903 | #127 |
| 2026-12-18 22:26 | daily | schedule | 25 | 11 | 90 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50401462730 | #126 |
| 2026-12-18 13:16 | daily | schedule | 25 | 10 | 91 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50303074607 | #125 |
| 2026-12-18 10:07 | daily | by hand or watchdog | 25 | 10 | 94 | published |  | 50272800863 | #123 |
| 2026-12-18 05:34 | daily | by hand or watchdog | 25 | 10 | 101 | published |  | 50233298834 | #121 |
| 2026-12-17 22:29 | daily | schedule | 25 | 18 | 110 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50173245087 | #118 |
| 2026-12-17 13:42 | daily | schedule | 25 | 18 | 104 | not published | the safety check found changes to data that the new models should not touch (records); Cause found later: old records carried dates that moved with the build day, so they looked changed. Fixed in PR 119. | 50066732388 | #115 |
| 2026-12-17 00:37 | daily | schedule | 25 | 18 | 105 | published |  | 49942982580 | #114 |
| 2026-12-16 17:31 | daily | schedule | 25 | 19 | 118 | published |  | 49860125096 | #113 |
| 2026-12-16 08:50 | daily | schedule | 25 | 19 | 123 | published |  | 49757265622 | #111 |
| 2026-12-16 02:36 | daily | schedule | 25 | 19 | 138 | published |  | 49702935451 | #110 |
| 2026-12-15 14:26 | daily | schedule | 25 | 21 | 144 | published |  | 49562809911 | #109 |
| 2026-12-15 02:34 | daily | schedule | 25 | 21 | 125 | not published | the safety check found changes to data that the new models should not touch (records); Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49447848785 | #106 |
| 2026-12-14 08:17 | daily | schedule | 25 | 22 | 110 | not published | the safety check found changes to data that the new models should not touch (records); Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49242726574 | #100 |
| 2026-12-13 22:10 | daily | schedule | 25 | 22 | 130 | published |  | 49170685099 | #95 |
| 2026-12-13 07:44 | daily | schedule | 25 | 22 | 125 | not published | the safety check found changes to data that the new models should not touch (records); Likely cause: new speed measurements shifted the predicted speeds of other models. Fixed in PR 157, which compares like with like. | 49083382804 | #90 |
| 2026-12-12 22:40 | daily | schedule | 25 | 22 | 136 | published |  | 49035676807 | #89 |
| 2026-12-12 09:55 | daily | schedule | 25 | 22 | 136 | published |  | 48960339261 | #88 |
| 2026-12-11 23:52 | daily | schedule | 25 | 23 | 157 | published |  | 48901428567 | #87 |
| 2026-12-10 23:27 | daily | schedule | 25 | 24 | 180 | not published | passed the safety check, but GitHub could not merge it into the newer main; Likely cause: the run had started from an older version of main. Fixed in PR 157. | 48672499554 | #86 |
| 2026-12-10 21:02 | daily | by hand or watchdog | 25 | 24 | 179 | published |  | 48646838323 | #84 |
