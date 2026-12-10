# How the atlas stays current

The atlas is updated in two ways, both by `.github/workflows/monthly-refresh.yml` on
GitHub-hosted runners (secret: `HF_TOKEN`; no other service is involved).

| | Live update | Monthly refresh |
|---|---|---|
| When | daily, 06:41 UTC (second slot 18:41 UTC, since GitHub can drop scheduled runs) | 05:17 UTC on the 2nd of each month |
| What is re-pulled | only the newly admitted models (Hub detail call, quantized variants, model-card scores) | the whole Hub catalog and every leaderboard |
| What changes | the sub-areas of the new models (their frontier, normalized scores and cells) | everything |
| Measured | speed and quality of the new models (same harnesses, same caps) | speed and quality of every new, unmeasured model |
| Lands on main | merged by the workflow if the scope check passes, then the site is redeployed | reviewed PR, the month's snapshot |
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

1. **Watch** (`tools/watch_releases.py`, about 5 minutes). For each listing of the monthly
   ingest (one per v1 pipeline tag, plus the parameter-range slices in
   `config/sources.yaml`), list the newest 1,000 repos and the 1,000 trending ones; also
   list the newest repos of every publisher with at least 3 models in the atlas. A repo is
   admitted if it is not in the atlas yet, was created in the last 45 days, has a v1 pipeline
   tag, is not a quantized repackage, adapter or re-upload (the ingest's own filters), and
   passes the same download and like bar the monthly ingest would apply to it, or comes from
   a known publisher and has at least 5 likes. Ids on `hf_inventory.allowlist` (for example models
   a leaderboard scored) that are not in the atlas yet are admitted whatever their age or
   popularity, up to 10 a day. At most 25 a day in all: forced ids, then allowlist, then most liked. Nothing
   admitted: the run ends here.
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
   must be identical to main. If so the update is LOCAL.
5. **Publish.** A PR `data-live/<date>-<run>` with the changelog and the scope check. A LOCAL
   update is merged by the workflow and the site is redeployed (`pages.yml` is dispatched,
   since merges made with the workflow token trigger no workflows). A non-local update waits
   as a PR. Setting the repository variable `LIVE_AUTOMERGE=false` makes every live update
   wait for review.

Evidence levels are unchanged: Hub metadata and model-card scores are PUBLISHED, harness
results are MEASURED, speed estimates are PREDICTED. Leaderboard scores (LMArena, MTEB,
Open LLM Leaderboard and the others) are re-pulled only by the monthly refresh, so a model
released mid-month carries its model-card scores and its own measurements until then.

## Monthly refresh

Unchanged from before: re-pull everything, measure every new unmeasured model (caps 400 speed,
60 quality), rebuild, changelog, PR. It is the month's reviewed snapshot; the live updates
between two monthly refreshes are listed in `docs/changelog/live/`.

## Manual runs

- Add specific models now: Actions > monthly-refresh > Run workflow, mode `live`,
  `force_ids` = `org/model,org/model2` (skips every filter and bar; still counts toward the
  daily cap of 25).
- Test from a `claude/**` branch: push a commit whose message contains
  `[refresh mode=live max_admit=2]` (optionally `force_ids=...`, `reuse_run=<run id>`); the
  result is committed back onto that branch and no PR is opened.
