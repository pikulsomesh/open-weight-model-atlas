# Do models without a score in the atlas have one somewhere else?

We drew 200 of the 3,364 small models without any score, in proportion to area and downloads, and searched for each one twice. The first search stopped at the first score it found. The second looked for scores from outside parties.

## Found (weighted to all 3,364)

| | First search | After the second |
|---|---|---|
| A published score exists somewhere | 69% (62 to 75) | 71% (64 to 77) |
| A score from an outside party | 9% (6 to 14) | 32% (26 to 39) |
| Only the developer's own score | 60% (53 to 67) | 39% (32 to 46) |
| No score found | | 27% (22 to 34) |

- Counting all 3,981 small models, 42% (37 to 48) have a score from an outside party or from our own tests.
- **The first search undercounted outside scores about threefold**, because it stopped too early. Any count of this kind should say when the search stops.
- Only 15 of the 44 outside scores added by the second search are on a benchmark the atlas uses, so most cannot be compared with each other.
- So "no score in the atlas" does not mean "never tested".

A second reader coded 50 of the 200 again for the first search: 90% agreement, kappa 0.79. Both readers were Claude, and the second had seen the overall totals but no answer for any model. This shows consistency, not correctness.

## Limits

The searches read stored copies of web pages. The outside share is still a lower bound. No person has checked the codes yet; a check by people is running, so the codes for each model are not published here until it ends.

## Files

The rules fixed before each search (`PROTOCOL_*.md`), the totals (`summary_*.json`), `make_sample.py` and `estimate.py`. Rerunning them needs the codes.
