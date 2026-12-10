# Anonymous release plan for double-blind review

Status: draft, 2026-11-30. Applies to the gated ICML 2027 attempt (see
`docs/venue_plan.md`) and carries over to NeurIPS 2027 E&D if we fall back.

## What the rules say

ICML 2027's call keeps the 2026 anonymity, supplementary and preprint rules
([2027 CFP](https://icml.cc/Conferences/2027/CallForPapers),
[2027 author instructions](https://icml.cc/Conferences/2027/AuthorInstructions)).
Quotes are from the 2026 author instructions unless marked.

| Question | Rule | Source |
|---|---|---|
| Anonymous code links | "Submission of code through anonymous GitHub repositories is also allowed; however, they have to be on a branch that will not be modified after the submission deadline." The link goes "in a standalone text file in a submitted zip file." | [Author instructions 2026](https://icml.cc/Conferences/2026/AuthorInstructions) |
| Public repo links | Authors "should refrain from including acknowledgements, grant numbers, or links to public code repositories in their submissions." | same |
| Supplementary | "The supplementary material must also be anonymized." Code as "either a zip file or a pdf". "There is no separate deadline for Supplementary Material." | same |
| Code visibility | "the submitted code will not be made public." | [FAQ](https://icml.cc/FAQ/submitted-code-anonymized) |
| Links in general | In rebuttals, reviewers "are not required to follow" links, and responses "should not contain non-anonymized URLs, URLs for personal websites." | [Peer review FAQ 2026](https://icml.cc/Conferences/2026/PeerReviewFAQ) |
| Live demos / project sites | Not addressed anywhere we found. | — |
| Preprints | "Authors are allowed to post versions of their work on preprint servers such as arXiv", but the work must never be "advertised as an ICML submission" during review. | [CFP 2026](https://icml.cc/Conferences/2026/CallForPapers) |
| Concurrent work (2027, new) | "Works made public less than two months before the full-paper deadline are considered concurrent." | [CFP 2027](https://icml.cc/Conferences/2027/CallForPapers) |
| Open item | The 2027 CFP says updates to the submission process will be announced "by late November". Re-check the author instructions and the contribution-types page before the Jan 8 go/no-go. | [CFP 2027](https://icml.cc/Conferences/2027/CallForPapers) |

## What we conclude

1. **A live deployment is not needed.** Nothing requires one, reviewers need not
   follow links, and the paper must stand on its own. The demo is a nice extra,
   not evidence. Every number the paper uses comes from the frozen snapshot in
   the supplementary zip.
2. **The code is the primary artifact.** Ship it twice: as a zip inside the
   supplementary material (safest, nothing external), and as an anonymous mirror
   link in a text file inside that zip.
3. **The public site may stay up**, the same way an arXiv preprint may. It must
   never say it is under review at ICML, and the paper must not link it.
4. **If we offer an anonymous live demo, it is optional and static.** Because the
   site has no backend and no analytics, a reviewer who opens it only contacts
   the static host, Hugging Face (model files) and jsDelivr (runtime). We learn
   nothing about who visited, which keeps reviewer anonymity intact too.

## How to host anonymously

| Piece | Recommended host | Notes |
|---|---|---|
| Code mirror | [Anonymous GitHub](https://anonymous.4open.science) mirror of a frozen branch `icml2027-submission` | The service rewrites links and hides the account. Freeze the branch at the deadline, as ICML requires. Its terms let us set an expiry date after the review period. |
| Code zip | Supplementary material | Built from the same frozen commit with identifying strings removed (see checks below). |
| Data snapshot | Inside the supplementary zip (atlas.json, CSVs, license quotes) | For NeurIPS, use an anonymous Hugging Face dataset with a Croissant file instead (their hosting rules require it). |
| Live demo (optional) | Anonymous GitHub's static page view of the same mirror, or a GitHub **organization** with a neutral name and its own Pages site | Verify that Anonymous GitHub serves `site/` correctly (the demo uses a module Web Worker and relative paths). An organization owned by the main account is allowed by GitHub's terms, while a second free personal account is not. Keep org membership private. |
| DOI (Zenodo) | Only after acceptance or at v1.0 | Zenodo records name their creators and have no anonymous mode, so a DOI before decisions would reveal the authors. Phase 8 already places Zenodo at v1.0. |

## How the site supports this

- `site/config.js` is the only file under `site/` that holds the repository link
  and the issue link used for opt-in speed sharing.
- `site/config.anonymous.js` is the anonymous variant: no names, no repo links
  (an Anonymous GitHub URL is allowed), and no issue sharing, so measurements can
  only be copied to the clipboard.
- `tools/check_anonymity.py site` fails if any other file under `site/` names the
  owner, a GitHub account or repo, an e-mail address or a tracking service. It
  runs in `make validate` and in the `demo-browser` workflow.
- `.github/workflows/pages.yml`, run by hand with `anonymous: true`, swaps the
  config, runs the check and uploads the result as the `site-anonymous` artifact
  for an anonymous host. It never deploys that copy to this account's Pages URL,
  because the URL itself names the account.

## Checklist before submitting (Jan 22, 2027)

- [ ] Re-read the 2027 author instructions for the late-November changes.
- [ ] Create the `icml2027-submission` branch; never push to it after the deadline.
- [ ] Create the Anonymous GitHub mirror of that branch; set expiry after decisions (May 3, 2027).
- [ ] Run `python tools/check_anonymity.py site` and a repo-wide search for names,
      accounts, e-mails and acknowledgements; also strip `.git`, commit metadata,
      and author fields in `pyproject.toml`, `CITATION.cff` and notebooks from the zip.
- [ ] Build the supplementary zip; put the mirror URL in `CODE_LINK.txt` inside it.
- [ ] Paper: no link to the public site or the named repo; self-citations in the third person.
- [ ] Optional: deploy the `site-anonymous` artifact and test it from a logged-out browser.
- [ ] No posts that call the work an ICML submission until decisions.

## Keeping the anonymous copies in sync (added 2026-12-09)

The owner asked that the anonymous copies follow every change until the
submission freeze. `.github/workflows/anon-sync.yml` regenerates the branch
`icml2027-submission` from `main` on every push, and the anonymous mirror and
the anonymous site both follow that branch. Setup, host choice and the freeze
step: [`submission/README.md`](../submission/README.md).
