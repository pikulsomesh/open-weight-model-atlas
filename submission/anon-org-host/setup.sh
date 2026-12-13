#!/usr/bin/env bash
# One-time setup of the neutral organization's review repository.
# Run on your own computer after creating the EMPTY public repository
# (no README, no license) in the organization:
#   bash setup.sh <org>/<repo>
# It makes one commit that adds .github/workflows/sync.yml, authored and
# committed as "Anonymous" with a non-routable address, and pushes it.
# Your GitHub sign-in is only used to push; it is not written into the commit.
set -euo pipefail
target="${1:?usage: setup.sh <org>/<repo>}"
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
git init -q -b main "$work"
mkdir -p "$work/.github/workflows"
cp "$here/sync.yml" "$work/.github/workflows/sync.yml"
cd "$work"
git add .github
GIT_AUTHOR_NAME=Anonymous GIT_AUTHOR_EMAIL=noreply@example.invalid \
GIT_COMMITTER_NAME=Anonymous GIT_COMMITTER_EMAIL=noreply@example.invalid \
  git -c commit.gpgsign=false commit -q -m "Add sync workflow"
git log -1 --format='Commit: %h  author=%an <%ae>  committer=%cn <%ce>'
git push "https://github.com/${target}.git" main
echo "Pushed. Now add the secret and variable, set Pages to GitHub Actions, and run the sync workflow."
