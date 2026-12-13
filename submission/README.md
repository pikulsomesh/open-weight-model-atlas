# Submission package (double-blind review)

Everything a reviewer can open is generated from `main`, so the anonymous copies
never drift from the named repository and site. Rules and venue background:
[`docs/anonymity.md`](../docs/anonymity.md), [`docs/venue_plan.md`](../docs/venue_plan.md).

| Piece | Where it comes from | Status |
|---|---|---|
| Anonymous branch `icml2027-submission` | `.github/workflows/anon-sync.yml` rebuilds it on every push to `main` (and every 6 hours, to catch merges made by other workflows) with `tools/anonymize_repo.py` and the rules in `anonymize.yaml` | automatic |
| Anonymous code mirror | anonymous.4open.science, tracking that branch with auto-update on | one-time setup by the owner (below) |
| Anonymous org repository and site | `small-model-edge-atlas/atlas`, kept equal to that branch every hour by `anon-org-host/sync.yml`, which also publishes https://small-model-edge-atlas.github.io/atlas/ | one-time setup by the owner (below) |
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

**Anonymous organization repository and site (about 5 minutes, from a computer)**

The organization `small-model-edge-atlas` exists; keep your membership private
(organization > People > your name > Private).

1. In the organization, create a **public, empty** repository named `atlas`
   (no README, license or .gitignore).
2. From a checkout of this repository run
   `bash submission/anon-org-host/setup.sh small-model-edge-atlas/atlas`.
   It pushes one commit that adds the sync workflow, authored and committed as
   `Anonymous <noreply@example.invalid>`. Do not use the web editor, which would
   put your name on the commit.
3. In `atlas`: Settings > Secrets and variables > Actions:
   - secret `SOURCE_REPO` = this repository's `owner/name` (a secret so the
     run logs mask it; the source is public, so no token or deploy key is needed),
   - variable `SOURCE_BRANCH` = `icml2027-submission`,
   - optional secret `ANON_FORBID_TERMS` = private terms, one per line (the same
     list as `ANON_EXTRA_TERMS` here); the sync refuses to push if one appears.
4. Settings > Pages > Source: GitHub Actions.
5. Actions > sync > Run workflow. After that it runs every hour; each change
   arrives as one commit by `github-actions[bot]` with its noreply address.

What stays visible: GitHub's public activity feed for a repository names the
account that created it and pushed the setup commit, for about 90 days. A
reviewer would have to query the API on purpose to see it, but it is a real
link; reviewers get the anonymous.4open.science URL as the code link, and the
organization site only as the demo link.

Why GitHub Pages: the site's largest data file is over 30 MB, above Cloudflare
Pages' 25 MiB per-file limit and Netlify's 10 MB guidance, while Pages allows
100 MB per file. An organization owned by the main account is allowed by
GitHub's terms, unlike a second personal account.

## Freeze (at the submission deadline)

1. Merge a PR that sets `frozen: true` in `anonymize.yaml`. After that the sync
   workflow leaves the branch alone, and the organization repository keeps the
   frozen copy (its hourly sync then finds nothing new). Optionally disable its
   sync workflow too.
2. Turn off auto-update on the anonymous mirror.
3. Build the supplementary zip from the frozen branch:
   `git fetch origin icml2027-submission && git worktree add /tmp/frozen FETCH_HEAD &&
   python tools/build_supplementary.py --tree /tmp/frozen --out dist/supplementary.zip --code-link <mirror URL> --site-link <site URL>`
