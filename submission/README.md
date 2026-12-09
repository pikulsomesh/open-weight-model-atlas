# Submission package (double-blind review)

Everything a reviewer can open is generated from `main`, so the anonymous copies
never drift from the named repository and site. Rules and venue background:
[`docs/anonymity.md`](../docs/anonymity.md), [`docs/venue_plan.md`](../docs/venue_plan.md).

| Piece | Where it comes from | Status |
|---|---|---|
| Anonymous branch `icml2027-submission` | `.github/workflows/anon-sync.yml` rebuilds it on every push to `main` with `tools/anonymize_repo.py` and the rules in `anonymize.yaml` | automatic |
| Anonymous code mirror | anonymous.4open.science, tracking that branch with auto-update on | one-time setup by the owner (below) |
| Anonymous site | a neutral GitHub organization's Pages site, built from that branch by `anon-site-host/deploy.yml` | one-time setup by the owner (below) |
| Croissant record, datasheet | `paper/metadata/` (`make croissant`; anon-sync refreshes the record on every sync) | automatic / by hand |
| Reproducibility checklist | [`reproducibility_checklist.md`](reproducibility_checklist.md) | written |
| Supplementary zip | `tools/build_supplementary.py` on a checkout of the frozen branch (CODE_LINK.txt, checklist, SHA-256 manifest; about 14 MB) | at freeze |

## What the anonymizer does

1. Copies every tracked file except the `exclude` list (planning notes, manuscript
   drafts, rebuttal material, `CITATION.cff`, `.zenodo.json`, the anonymizer itself).
2. Rewrites repository, run and site links to the anonymous mirror and site
   (`ANON_REPO_URL`, `ANON_SITE_URL` repository variables; placeholders until set),
   and replaces the owner's name and account.
3. Redacts private terms from the `ANON_EXTRA_TERMS` secret, one per line. Those
   terms are never written into the repository.
4. Moves `.github/` to `ci/` (the Actions token may not write workflow files, and the
   copied workflows then cannot run) and puts a one-line note on top of `README.md`.
5. Scans every file, text and binary, against the `forbid` list and the private
   terms, and fails the run if anything is left.
6. Builds the anonymous site from the copy and runs `tools/check_anonymity.py --strict`
   on it, then commits the copy to the branch as `Anonymous`.

Local dry run: `python tools/anonymize_repo.py --out /tmp/anon`.

## One-time setup (owner)

**Anonymous code mirror (about 2 minutes)**

1. Open https://anonymous.4open.science and log in with GitHub.
2. Choose "Anonymize", paste this repository's URL and pick the branch `icml2027-submission`.
3. Terms to anonymize: the owner's name, the GitHub account name, and any other
   private term (the branch already has them replaced; this is a second layer).
4. Options: turn on auto-update, set expiration to "remove" after May 3, 2027
   (ICML final decisions), and keep the default conference field empty.
5. Save, copy the mirror URL (`https://anonymous.4open.science/r/<id>`), and add it
   as the repository variable `ANON_REPO_URL` (Settings > Secrets and variables >
   Actions > Variables). The next sync rewrites every link to point at it.

**Anonymous site (about 5 minutes)**

1. Create a free GitHub organization with a neutral name (GitHub > Your
   organizations > New organization > Free). Keep your membership private
   (organization > People > your name > Private).
2. In it, create a public repository (for example `atlas`), with no README.
3. Add `.github/workflows/deploy.yml` with the content of
   [`anon-site-host/deploy.yml`](anon-site-host/deploy.yml). To keep the commit
   unnamed, push it from a clone with `git -c user.name=Anonymous -c
   user.email=anonymous@example.invalid commit` rather than the web editor.
4. Settings > Pages > Source: GitHub Actions.
5. Settings > Secrets and variables > Actions: secret `SOURCE_REPO` = this
   repository's `owner/name`, variable `SOURCE_BRANCH` = `icml2027-submission`.
6. Actions > deploy > Run workflow. The site appears at
   `https://<org>.github.io/atlas/`; add that as `ANON_SITE_URL` here.

Why this host: the site's largest data file is over 30 MB, above Cloudflare
Pages' 25 MiB per-file limit and Netlify's 10 MB guidance, while GitHub Pages
allows 100 MB per file and serves the site exactly as the live one. An
organization owned by the main account is allowed by GitHub's terms, unlike a
second personal account.

## Freeze (at the submission deadline)

1. Merge a PR that sets `frozen: true` in `anonymize.yaml`. After that the sync
   workflow leaves the branch alone, and the deploy workflow keeps serving the
   frozen copy.
2. Turn off auto-update on the anonymous mirror.
3. Build the supplementary zip from the frozen branch:
   `git fetch origin icml2027-submission && git worktree add /tmp/frozen FETCH_HEAD &&
   python tools/build_supplementary.py --tree /tmp/frozen --out dist/supplementary.zip --code-link <mirror URL> --site-link <site URL>`
