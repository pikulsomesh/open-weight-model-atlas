# Writing guide for the paper, the arXiv version and the site

*Applies to every piece of prose the project publishes. Set by the owner on 2026-11-30.*

## 1. Disclose the AI collaboration, plainly

This project is built in collaboration with an AI assistant: code, analysis and first drafts. The owner reviews, verifies and approves everything. Say so.

- **ICML 2027** requires an *AI Disclosure Statement* for "substantive use of generative AI tools in conducting the research": ideation, maths, experimental design, code generation, data analysis, literature synthesis, substantial drafting. Routine editing (spelling, grammar, formatting) needs no disclosure. The statement does not count toward the page limit. Where AI is part of the method, describe it well enough to reproduce. Authors "remain fully responsible for the correctness, originality, and integrity of all submitted content". Papers that do not conform are rejected without review. (Call for Papers, read 2026-11-30. The separate page `icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors` still needs reading before submission.)
- **arXiv**: AI tools "should not be listed as an author". Significant use of text-to-text generative AI must be reported "consistent with subject standards for methodology", and each author takes "full responsibility for all its contents, irrespective of how the contents were generated" (moderation policy, read 2026-11-30).
- The disclosure lists each use (literature, code, design and analysis, drafting) and what the authors did to check it. It must be true. Edit it when the workflow changes.

We do not try to evade AI-text detectors. The protection is honest disclosure plus the owner's real rewrite of the sections that carry the paper's voice.

## 2. Author-review markers

Put these as LaTeX comments (or HTML comments on the site) on their own line, directly above the text they refer to:

| Marker | Use it for |
|---|---|
| `% AUTHOR-REWRITE:` | Text whose voice must be the owner's: title, abstract, intro opener, contribution list, conclusion, the disclosure statement. |
| `% AUTHOR-DECIDE:` | A framing call. Always give two options (Option A, Option B) and one line on the trade-off. |
| `% AUTHOR-VERIFY:` | A number, quote or citation, with the source to check it against. Use it for anything read only at abstract depth. |
| `% AUTHOR-STORY:` | A place where the owner's first-hand reasoning ("why I did it this way") would replace generic text. |

`python paper/review_sheet.py` collects every marker, `\PENDING{}` and `\TODO{}` into `paper/AUTHOR_REVIEW.md`. Rerun it after each change. Never write a comment marker in the middle of a line of prose: `%` hides the rest of the line.

## 3. Numbers and evidence

- Every number in the paper comes from `paper/figures.py` (`\AV{key}`), or it is cited to a source. No number is typed in by hand.
- MEASURED, PUBLISHED and ESTIMATED are never mixed in one figure or sentence without saying so.
- A result that is not in yet is a red `\PH{}` or `\PENDING{}`, never a plausible-looking guess.
- Cite only works listed in `docs/project-knowledge/11_related_work_notes.md`. State the claim at the depth we read it.

## 4. Style

Write as a careful researcher writing to a colleague.

- **Lead with the specific.** "On a 16 GB machine the median sub-area reaches 87% of the open frontier" beats "our results show significant insights into hardware constraints".
- **One claim per sentence.** Short sentences. Full sentences, not fragments.
- **Plain verbs.** Use, show, measure, find. Not leverage, showcase, underscore, delve.
- **Banned words and habits:** delve, landscape, crucial, pivotal, seamless, robust (unless statistical), comprehensive, holistic (except HELM's name), cutting-edge, unlock, empower, realm, tapestry, paramount, "it is worth noting", "in summary", "in conclusion", "plays a key role", "not only ... but also". No filler triplets ("fast, flexible and powerful"). No em-dashes in prose; use a full stop, a colon or a comma. No closing sentence that just repeats the paragraph.
- **Hedge once, precisely.** "Read at abstract depth only" or "two text tasks only", not "may potentially suggest".
- **Neutral about vendors.** Quote license text and describe what it says; no adjectives about organisations.
- **Never mention an employer**, and never add a "personal work" disclaimer, anywhere in the repo, site or paper.

## 5. Front matter checklist (paper)

- [ ] Title: says what the artifact is or the question it answers, under ~15 words, no colon-stacked buzzwords.
- [ ] Abstract (one paragraph, ~200 words): problem; what the artifact is; what each record holds; 3–4 findings with numbers; what is released and under which license.
- [ ] Contributions: 3–4 items, each one defensible claim, each pointing to a section.
- [ ] Anonymity: no names, no `pikulsomesh/...` links, no live-site URL; only the anonymous mirror and dataset.
- [ ] Impact statement and AI Disclosure Statement present, before the references.
- [ ] Body within 8 pages (the paper CI reports the page where the Impact Statement starts).
