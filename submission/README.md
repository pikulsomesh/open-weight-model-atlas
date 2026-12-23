# Anonymous copies for double-blind review

**Off since 2026-12-22.** The anonymous repository, website and anonymous.4open.science copy were removed. To use them again:

1. Uncomment the triggers in `.github/workflows/anon-sync.yml`, and run it once.
2. Make a new anonymous repository with `anon-org-host/setup.sh`, and a new anonymous.4open.science copy.
3. Put their addresses under `placeholders` in `anonymize.yaml`.

The rest of this page describes how it works when it is on.

The anonymous copies are generated from `main`, so they hold the same code, data and results as this repository.

| Copy | How it follows `main` |
|---|---|
| Branch `icml2027-submission` | `.github/workflows/anon-sync.yml` rebuilds it on every push to `main` and every 6 hours, with `tools/anonymize_repo.py` and the rules in `anonymize.yaml` |
| Anonymous repository and website | `anon-org-host/sync.yml` runs there every hour, copies that branch and publishes the site |
| anonymous.4open.science | refreshed by hand by the account owner; do this just before a submission |

The branch keeps its first name because the copies look it up by name. It is not tied to a venue.

## What the anonymizer does

1. Copies every tracked file except the `exclude` list in `anonymize.yaml` (this folder, `CITATION.cff`, the update log, the anonymizer itself).
2. Points repository, run and site links to the anonymous copies, and replaces the owner's name and account.
3. Redacts private terms from the `ANON_EXTRA_TERMS` secret, one per line. They are never written into the repository.
4. Moves `.github/` to `ci/`, so the copied workflows cannot run, and puts a note at the top of `README.md`.
5. Scans every file against the `forbid` list and the private terms, and fails the run if anything is left.
6. Builds the anonymous site from the copy, runs `tools/check_anonymity.py --strict` on it, and commits the copy as `Anonymous`.

Try it locally: `python tools/anonymize_repo.py --out /tmp/anon`.

## Freeze for a submission

1. Refresh the anonymous.4open.science copy.
2. Merge a pull request that sets `frozen: true` in `anonymize.yaml`. The branch and the copies that read it then stay as they are.
3. If the venue wants a supplementary zip:
   `git fetch origin icml2027-submission && git worktree add /tmp/frozen FETCH_HEAD &&
   python tools/build_supplementary.py --tree /tmp/frozen --out dist/supplementary.zip --code-link <mirror URL> --site-link <site URL>`
