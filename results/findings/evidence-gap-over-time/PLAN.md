# Is the evidence gap closing or growing? Rules fixed before the results

Written 2026-12-22, before any number below was computed. A file in this folder, not an external registration.

**Already known when this was written.** The turnover analysis: outside score within six months for 15 to 25% of 2024 releases, 4 to 8% of 2025, 0.2 to 3% of 2026, all areas together and language against the rest. The completeness analysis: outside scores per release year before and after adding missed and unread boards. The release date of the newest model each source has scored (13 of the 17 score lists scored nothing released after September 2025). So the overall direction was known. Not known: any result by area other than language, by half-year, the waiting curves, how much of the fall is due to sources stopping, or anything about changes between builds.

## Question
Does a small open model released today stand a better or worse chance of an outside score than one released two years ago, after the same wait?

## Data and definitions
- Snapshot 2026-12.2. Population: original models with role edge.
- **Outside score**: a normalized score whose evidence is PUBLISHED, the main rule (455 models). Model-card scores and our own runs do not count. Sensitivity: any published raw score, including IFEval without the chat template.
- **Release**: Hub date. Models before 2024 are shown for context only, because March 2022 is the Hub's earliest date and early dates are often upload dates.
- **Date of a score**: an interval, as in turnover/cohort.py. "Low" counts scores that certainly arrived in time, "high" those that may have. The truth lies between them.
- **Equal wait**: share with an outside score within 6 months of release (main), 3 and 12 (secondary). A model counts only if it is at least that old.
- **Early window**: released in 2024. **Late window**: released 2025-07-01 up to six months before the snapshot.

## 1. Direction, overall and by area
Intervals: 95%, 2,000 resamples of whole publishers. Verdict for each of the eight areas:
- *Falling*: the upper limit of the late high share is below the lower limit of the early low share. *Rising*: the reverse.
- *Not resolved*: anything else. *Too few*: under 30 models in a window, or under 5 models with a score in both windows together.
Also stated: whether a verdict survives 99.4% intervals (eight areas).

## 2. Waiting time
Share scored against months since release, low and high curve, by half-year, censored at the snapshot (Kaplan-Meier). Reported: the wait by which 5, 10 and 50% have a score, or "not reached". Never report the mean wait of scored models alone, since most are never scored.

## 3. What the change is made of
Each explanation is tested by taking it away:
a. *Less time*: change in the share scored to date against change at equal wait.
b. *Area mix*: late window reweighted to the early window's areas.
c. *Catalog*: the 100 most downloaded models of each half-year; and without models added because a leaderboard listed them.
d. *Sources stopping*: a model is **covered** if a source for its task has scored any model, of any size, released on or after that model's date. Share scored = share covered x share scored among covered. The fall is split between the two factors (average of both orders).
e. *Atlas reading more*: add missed scores, then unread boards. These have no dates, so the test is the worst case for a fall: late models with all added evidence counted as in time, against early models with only certain, published scores. If the fall survives that, reading more cannot explain it.
f. *One source*: repeat without the Open LLM Leaderboard, and without each other source in turn.

"The gap is growing" may be written only if the overall fall holds under a, b, c and e. If it fails one, the sentence must name it. If d accounts for most of the fall, the sentence must say the sources stopped, and not that models are ignored.

## 4. Measure for weekly snapshots
Reads an atlas file only. For two dates it reports:
1. Share with an outside score at equal wait, by release quarter, at 3 and 6 months, low and high.
2. The change in the standing share, split so that the parts add up exactly: models added, models removed, scores that are certainly new, scores the atlas caught up on, scores that could be either, scores withdrawn.
3. The same shares for a fixed list of sources (those in 2026-12.2) and for all sources read at the time.
4. A record of the first build in which each model and source appeared together. From the first weekly rebuild on, this dates every score to within a week, so the ranges narrow.
A new score is *certainly new* if its source is on the fixed list and the score is dated after the previous build, or its model was released after it. It is *caught up* if the source is new to the atlas, the model was not in the catalog before and is older than the previous build, or the score is dated before the previous build. Otherwise *either*.

**Verdict rule for March**, same windows moved forward: "closing" or "growing" only if intervals separate as in section 1; otherwise "no change established". The tool prints the sentence. I will also report the smallest change that March could establish.

The tool is tried on past builds whose causes are known (the catalog sweep of 11 December, the embeddings repair of 18 December, daily updates).

Changes to these rules are listed in README.md under "Changes after the plan".
