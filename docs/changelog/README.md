# Atlas changelog

One file per refresh, `YYYY-MM-DD.md`, written by `.github/workflows/monthly-refresh.yml`
(`tools/refresh_changelog.py`). Each lists the before/after counts by evidence level, the edge
models added and removed, the speed and quality rows measured in that run (new models only),
and the sub-areas whose top-scored edge model changed.

The full refresh runs weekly at 05:17 UTC on Saturdays (the first one of each month is also the
month's snapshot) and can be started by hand from the
Actions tab (`monthly-refresh`, "Run workflow"). It never commits to `main`: it opens a PR
from `data-refresh/<date>-<run>`, and merging that PR redeploys the site.
