# How the atlas stays current

The atlas is updated in two ways, both by `.github/workflows/monthly-refresh.yml` on
GitHub-hosted runners (secret: `HF_TOKEN`; no other service is involved).

| | Live update | Weekly full refresh |
|---|---|---|
| When | daily, 06:41 UTC (second slot 18:41 UTC, since GitHub can drop scheduled runs) | 05:17 UTC every Saturday (since 2026-12; before that, the 2nd of each month) |
| What is re-pulled | only the newly admitted models (Hub detail call, quantized variants, model-card scores) | the whole Hub catalog and every leaderboard |
| What changes | the sub-areas of the new models (their frontier, normalized scores and cells) | everything |
| Measured | speed and quality of the new models (same harnesses, same caps) | speed and quality of every new, unmeasured model |
| Lands on main | merged by the workflow if the scope check passes, then the site is redeployed | merged by the workflow if the weekly check passes, otherwise a reviewed PR; the first one of a month is also the month's snapshot |
| Record | `docs/changelog/live/<date>.md` + a merged PR | `docs/changelog/<date>.md` + a PR |

## Why a daily poll and not Hub webhooks

Hugging Face webhooks were checked first (docs: <https://huggingface.co/docs/hub/webhooks>,
read 2026-12-09):

- A webhook watches named repos or all repos of named users / organizations. A Hub-wide
  "every new model" feed is not self-serve ("not currently exposed to end users"), so new
  publishers would be missed, and small and sub-1B models often come from new publishers.
- Each webhook is limited to 1,000 triggers per 24 hours, and `repo.content` events from
  large organizations (every commit) would spend that quickly.
- A webhook POSTs to a public HTTPS endpoint and can only add an `X-Webhook-Secret` header.
  GitHub Actions has no public endpoint, and `repository_dispatch` needs an `Authorization`
  token header, so a relay (a Space or a serverless function) would have to run outside
  GitHub Actions. The project runs on Actions only.

A daily poll covers the whole Hub with about 400 list calls (about 75 listings twice, plus
about 325 known publishers), has no trigger cap and needs no relay. The cost is latency: a
release is picked up within 24 hours of crossing the inclusion bar, where a webhook would
start the rebuild at once (the rebuild and measurements then take 2 to 3 hours either way).

## Daily live update, step by step

1. **Watch** (`tools/watch_releases.py`, about 5 minutes). For each listing of the full
   ingest (one per v1 pipeline tag, plus the parameter-range slices in
   `config/sources.yaml`), list the newest 1,000 repos and the 1,000 trending ones; also
   list the newest repos of every publisher with at least 3 models in the atlas. A repo is
   admitted if it is not in the atlas yet, was created in the last 45 days, has a v1 pipeline
   tag, is not a quantized repackage, adapter or re-upload (the ingest's own filters), and
   passes the same download and like bar the full ingest would apply to it, or comes from
   a known publisher and has at least 5 likes. Ids on `hf_inventory.allowlist` (for example models
   a leaderboard scored) that are not in the atlas yet are admitted whatever their age or
   popularity, up to 100 a run. At most 150 a run in all: forced ids, then allowlist, then most liked. Nothing
   admitted: the run ends here. A model that qualified but that the build then left out (no size,
   no usable task) is listed with the reason in `data/live/not_added.json` and not picked again for
   14 days, unless it gets an entry in `curated/model_overrides.yaml` or is forced. (Until
   2026-12-22 the cap was 25 and such models were picked again on every run: on 2026-12-21 they
   took 11 of the 25 places while 93 qualifying models waited.)
2. **Ingest only those models** (`tools/live_ingest.py`). Start from the raw snapshot that the
   atlas on main was built from (`data/live/raw_source.json` names the run and artifact; every
   data build and refresh rewrites it, and raw artifacts are kept 90 days), add
   the new models' Hub metadata and quantized variants, and read their model-card scores.
   Every other row of the snapshot stays as it was.
3. **Build** (`make build`), then pick which of the admitted models can be measured
   (`tools/refresh_new_models.py --only-ids`), run speed (`bench-cpu.yml`) and quality
   (`quality-eval.yml`) on them only, and rebuild with the results.
4. **Scope check** (`tools/live_locality.py`). The affected sub-areas are those of the new
   models. A new model can become the best open model of its sub-area, so its whole sub-area
   is renormalized; every record, cell and frontier reference outside the affected sub-areas
   must be identical to a baseline: the same raw snapshot, code and measurements, built without
   the new models. (Comparing with main itself also flagged pipeline fixes already merged on main,
   and small shifts of the predicted speeds after new speed runs.) No model published on main may be
   missing. If both hold, the update is LOCAL.
5. **Publish.** A PR `data-live/<date>-<run>` with the changelog and the scope check. A LOCAL
   update is merged by the workflow and the site is redeployed (`pages.yml` is dispatched,
   since merges made with the workflow token trigger no workflows). A non-local update waits
   as a PR. Setting the repository variable `LIVE_AUTOMERGE=false` makes every live update
   wait for review.
   While a data PR waits for review, scheduled live runs pause for at most 2 days, then go on
   from main without it. Once newer data has landed, the older automated PR is closed, because it no
   longer applies. A manual run with `force_ids` always runs.

The scope check ignores build-date stamps: `accessed`, `as_of` and `retrieved_at`. Since the
2026-12.2 fixes, a score with no known evaluation date keeps an empty `as_of`. Many leaderboard
adapters stamp such a score with the ingest date, so `pipeline/normalize.py` drops an `as_of`
equal to the build date or to the raw snapshot's ingest date (`raw/ingest_date.txt`, written by
a full ingest and carried along by live runs). Before this, a live run on a later day than the
ingest kept those stamps as real dates, and the scope check failed on 21 frontier references
(Dec 18 to 20, 2026).

Evidence levels are unchanged: Hub metadata and model-card scores are PUBLISHED, harness
results are MEASURED, speed estimates are PREDICTED. Leaderboard scores (LMArena, MTEB,
Open LLM Leaderboard and the others) are re-pulled only by the weekly full refresh, so a model
released mid-week carries its model-card scores and its own measurements until then. The license texts
in `curated/license_batches/` are also fetched only by the weekly refresh (about 13 minutes).

## Keeping runs apart, and alerts

`tools/update_watch.py` does all of this; the thresholds are at the top of the file.

- Live and full runs queue separately, so a waiting full rebuild is never cancelled by a live run.
- A full rebuild waits for live runs that already started, so it starts from every model they added.
  Live runs do not start while a full rebuild is running, or (scheduled ones) while a `data-live/` or
  `data-refresh/` PR opened less than 2 days ago waits. The models wait for the next run.
- A live run that was queued while `monthly-refresh.yml` changed on main stops at once, because its old steps
  would run main's new scripts. The next run carries on.
- Scheduled live runs also pause from 16 hours before the weekly rebuild until it has started, because a
  live run can wait hours for runners. The rebuild picks up the same models.
- The `validate` and `demo` checks of an automatic pull request show as failed on the Actions page after a second.
  They never ran: GitHub holds the checks of pull requests that its own bot opens. The update run did the same
  tests and validation itself before it opened the pull request.
- If main gets other data while a live run is building, that run is dropped and the next one picks
  its models again.
- The weekly PR lists every published model that is missing from the rebuild, with the reason. It also
  counts the scores that would be lost per task: many in one task means a score source stopped answering.
- **Weekly check** (`holds()` in `tools/weekly_losses.py`): the weekly PR is merged by the workflow if every
  missing model is explained (renamed and there under its new name, or gone from the Hub, 25 at most; the
  changelog lists each one) and no task loses more than
  2 scores or 10% of its scores, whichever is more. Otherwise it waits for a person for 2 days; the next
  rebuild tries again. Rebuilds before 2026-12-26 always wait. The repository variable
  `WEEKLY_AUTOMERGE=false` makes every weekly PR wait.
- A failed run, or data waiting for review, opens an issue assigned to the repository owner ("Daily
  atlas update needs attention" or "Weekly atlas rebuild needs attention"). The next good run closes it.
- A measurement job that fails or loses its machine does not fail the update: the run goes on without its rows,
  the job stays red in the run, and the changelog counts the models that got a result.
- `.github/workflows/atlas-watchdog.yml` runs four times a day. It starts the weekly rebuild if none
  has started 5 hours after its slot, starts a live run if none ran for 30 hours, and opens an issue
  if no update has reached main for more than 3 days, or if `HF_TOKEN` or `TRAFFIC_TOKEN` is refused or
  expires within 14 days.
- `.github/workflows/atlas-extras.yml` runs after an update has reached main. It reads the extra data
  of the new models (files for bigger machines, extra tasks, languages) and commits only those files,
  so a source that fails or is slow never holds up the update.
- Every finished run, published or not, is recorded for good on the `growth-stats` branch: `UPDATE_RUNS.md`,
  `update_runs.csv` and the logs in `run_logs/` (`tools/run_history.py`, twice a day; GitHub itself deletes logs
  after 90 days). When the cause of a held or failed run is found, add it to `data/live/run_notes.json`.

## The What's new page

`site/whats-new.html` and its RSS feed (`feed.xml`) need no manual work.

- **Ledger.** Every refresh ends with `tools/atlas_changes.py record`, which compares the new
  `atlas.json` with `data/changes/state.json` (a compact copy of the last recorded build) and adds
  one file to `data/changes/builds/`: models added and removed, license changes, top 3 per task and
  device, best open model per task. Because the comparison is with the last *recorded* build, a data
  fix merged by hand is not lost: the next refresh records it first, as a correction (`fix`).
- **Page.** `tools/build_site.sh` runs `atlas_changes.py render`, which sums the entries into weeks
  (Monday to Sunday, UTC). A pick that moved and moved back within a week is not listed.
- **Feed.** One item per week, written 24 hours after the week ends and not changed afterwards. The
  pages workflow also runs every Tuesday so that the item appears in a week without data changes.
- **Top picks** repeat the site's default order (`drawShortlist` in `site/app.js`): models that fit the
  device, best score, then speed. Unscored models are left out. Change both together;
  `tests/browser/whats_new_offline.test.mjs` compares them.

## Weekly full refresh

Re-pull everything, measure every new unmeasured model (caps 400 speed, 60 quality per run),
rebuild, changelog, PR (`Weekly atlas refresh <date>`). It ran monthly until 2026-12 and runs
every Saturday since; the workflow file keeps its old name (`monthly-refresh.yml`). The live
updates between two full refreshes are listed in `docs/changelog/live/`.

Why weekly: leaderboard scores (LMArena, MTEB, Open LLM Leaderboard and the others) and the
download and like counts behind the inclusion bars change between releases, and the daily live
update does not re-pull them. A weekly rebuild keeps them at most 7 days old; the runner cost is
one ingest (about 2 hours) plus the measurements of the week's new models.

### Snapshot naming

Weekly refreshes are not new snapshots. The citable, versioned unit stays monthly:

- The first full refresh of a month (Saturday on day 1 to 7; its PR title ends in
  `(monthly snapshot YYYY-MM)`) is frozen as snapshot `YYYY-MM` under `snapshots/YYYY-MM/`. From 2027-01 on,
  `freeze-snapshot.yml` does this by itself: it takes the first full rebuild of the month that reached main,
  also if that was held and merged later, commits the frozen folder, and has `release-snapshot.yml` prepare
  the citable package as a draft release. Publishing the draft, and a DOI, stay with the author.
- Corrections of a frozen snapshot are `YYYY-MM.1`, `YYYY-MM.2` (as for 2026-12.1 and 2026-12.2).
- Every other weekly refresh is identified by its date and run (`docs/changelog/<date>.md`,
  branch `data-refresh/<date>-<run>`) and can be rebuilt from its `refresh-raw` artifact.

### Artifacts

`refresh-raw` (about 9 MB for a live run) is kept 90 days, so the raw inputs of every weekly
refresh in the last quarter can be rebuilt offline and live runs can still start from main's
snapshot when a full refresh PR waits for review. `refresh-meta` is kept 30 days, the
per-job catalogs 7 days. Raw inputs of a frozen monthly snapshot are copied into its release
archive, so they outlive the 90 days.

## Manual runs

- Add specific models now: Actions > monthly-refresh > Run workflow, mode `live`,
  `force_ids` = `org/model,org/model2` (skips every filter and bar; still counts toward the
  cap of 150).
- Test from a `claude/**` branch: push a commit whose message contains
  `[refresh mode=live max_admit=2]` (optionally `force_ids=...`, `reuse_run=<run id>`); the
  result is committed back onto that branch and no PR is opened.
