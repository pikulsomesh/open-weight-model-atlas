# Fresh-eyes review, 2026-11-30 (draft v0.1)

*A simulated ICML reviewer: an AI model given only the LaTeX sources, `OUTLINE.md` and the normalization doc, with no project context, asked for scores, rejection risks, overstated claims, anonymity issues, page fit and prose problems. It is a stress test, not a real review. The response table at the end lists what was changed in this PR and what stays open.*

## Verdict

**Weak reject (borderline), confidence 4/5**, even with placeholders filled credibly. Rises to weak accept if MEASURED retention (F3) lands in at least 4 areas with CIs and a commensurable metric, and the router study is either strengthened or demoted. **Risk that the evidence won't arrive in time: high.**

Scores: novelty 5, significance/utility 6, technical soundness 4, documentation 6, reproducibility 6, ethics/licensing 5, clarity 6.

## Top 8 rejection risks (ranked)

| # | Risk | Reviewer sentence to expect | Fix (effort) |
|---|---|---|---|
| 1 | **No real scientific finding.** F1, F2, F4 are descriptive; F3 is empty outside text; F5 is two text benchmarks. | "A useful engineering artifact; I could not identify a finding that changes how we understand quantization or deployment." | Make F3 the headline: MEASURED retention for ASR, a VLM, a retrieval model, an SD-class model and 3 text sizes, matched bits, bootstrap CIs, using the speed-harness downloads (2–3 weeks CI + 1 person-week). |
| 2 | **Retention is not commensurable across modalities.** WER ratio vs CLIP-score ratio vs accuracy ratio; CLIP score is insensitive; size is confounded (whisper-small 0.24B vs 7B text). | "'Speech degrades faster than text' is an artifact of metric choice." | Add a scale-free view (fraction of outputs that change; retention vs a floor baseline); compare only within size buckets; use GenEval or a human-aligned metric instead of CLIP score (~1 week). |
| 3 | **Headline reach number is built on ESTIMATED retention priors.** | "The main number is a function of the authors' own prior table." | Lead with the MEASURED/PUBLISHED-only version; show the estimated one as sensitivity (~1 day once data exists). |
| 4 | **Router study is weak and unpositioned.** Oracle routing to math/code specialists on GSM8K/HumanEval, where they were tuned; contamination likely; "four times larger" is ~5×; routing literature (RouteLLM, FrugalGPT, Hybrid LLM, cascades) missing. | "Known result, cherry-picked tasks, missing the routing literature." | Demote to an appendix use case unless the cross-modal arm lands; report realistic routers first; add routing literature (½ day to demote; 2+ weeks to strengthen). |
| 5 | **Coverage claims inflated.** 5 of 15 sub-areas are unscored or proxy; "speech" findings are ASR only. | "The abstract claims 15 sub-areas across five modalities; one third have no scores." | State scored sub-areas in abstract and Table 1; call speech findings ASR (~1 hour). |
| 6 | **"Speed on ten compute tiers" unsupported.** η is fitted on CPU + M2 only. | "The bandwidth model is calibrated on CPUs and extrapolated to GPUs without validation." | Validate on published GPU measurements, or state per tier: measured on 3, estimated on N, unavailable on the rest (~2 days). |
| 7 | **Validity evidence all pending.** Matching precision, κ, independent signals, sensitivity, self-report bias; S6 is not a sensitivity alternative; pre-registration has no external timestamp. | "Pre-registered in name only; no reliability numbers." | Hand-check 50 matches per area; double-code 40 license families; tag a pre-registration commit now; drop S6 or relabel (~1 week). |
| 8 | **Relicensing upstream data under CC BY 4.0.** | "The authors cannot relicense third-party benchmark results." | Per-source terms table; non-redistributable values released as pointers; CC BY scoped to the authors' own contributions (~2 days). |

## Overstated or unsupported claims (as flagged)

- Abstract: "never mixed" while Fig. 1 mixes estimated retention; calibration does not cover GPU tiers.
- Abstract: "four times larger" (7.6/1.5 ≈ 5×), oracle routing on two tasks.
- Abstract: 4-bit retention "for speech … image generation": ASR only, CLIP-type proxy, no owner for the runs.
- Abstract and conclusion: "monthly-refreshed" with at most 1–2 refreshes at submission.
- Intro: leaderboards "evaluate full-precision checkpoints on datacenter hardware and mix open and closed systems" is not true of MTEB as a whole; Open ASR reports RTFx.
- Intro: quantization studies are "one-off text-only evaluations on one or two machines", contradicted by PalmBench and MobileAIBench (many devices, LMMs).
- Intro: "nothing tells us whether speech or image generators degrade like text models do" contradicts §2's citations (Edge-ASR, LLaMA3 MLLM quantization).
- Intro: Lee et al. claim read at abstract depth only.
- §3.2: The Leaderboard Illusion cited for "mixing self-reports with measurements": miscitation.
- §4.2: "does not move when weak models are added" implies more stability than the method has (every score moves when the top model changes).
- §5: "fixed before the snapshot was frozen" with no verifiable commit yet.
- Impact statement: "lower energy" while energy is out of scope.
- AI disclosure: "every number … generated by released scripts" (license tiers are hand-coded; M2 runs are manual); "the authors rewrote …" is false until the AUTHOR-REWRITE markers are done.

## Anonymity and formatting

- `\anonurl`/`\anondata` are placeholders. Check the HF org, Zenodo depositor names, the Actions repository and any "site" reference before submission.
- Julia-1 router: if the authors are affiliated with its publisher, using it identifies them. Cite neutrally or swap.
- LaTeX comments contain branch names, internal paths and machine names: strip before uploading sources (supplement, arXiv).
- All `\PH`/`\PENDING`/`\TODO` markers and the missing-figure fallback must be gone; compile with the real style.
- Re-read the ICML 2027 generative-AI policy page. refs.bib holds first authors only; replace the UNVERIFIED Croissant citation with the NeurIPS 2024 D&B paper.

## Page fit (8 pages)

Likely over. In order: license-mix figure to appendix; maintenance details to appendix; trim the abstract's sub-area list (~60 words); router to appendix if text-only; speed figure to appendix or inset; related work to three paragraphs.

## Prose (10 items)

1. "The parts interact." → open with the concrete case.
2. "keeps evidence types apart, and stays current as new models appear every week" (triplet) → say what is built.
3. "is not a new benchmark … It is an evaluation resource that … , fills …, and labels …" ("not X; it is Y" + triplet).
4. "Three rules keep the taxonomy honest." → "Three rules constrain the taxonomy:".
5. "This rule answers a common objection …" → cut or cite correctly.
6. "the site says so on every license cell" → "the site" undefined, possible anonymity leak.
7. "this is the claim reviewers should weigh most" → never address reviewers.
8. "Atlas is meant to support a concrete use:" → "A motivating deployment pattern is …".
9. Conclusion's parallel "Its matrix view shows … Its measurements show …" → one finding and its number.
10. Abstract opener "Choosing an open-weight model is a joint decision" → lead with the number.

## Response in this PR

| Item | Status |
|---|---|
| Risk 1 (finding) | Open. Speed thread took on MEASURED retention for ASR → embeddings → VLM → image generation; router thread is adding a cross-modal arm. Headline choice is an AUTHOR-DECIDE marker. |
| Risk 2 (commensurability) | Partly. Text now commits to within-size-bucket comparison and a scale-free "outputs changed" view; metric choice for image generation flagged TODO. |
| Risk 3 (estimated reach) | Fixed in code: `figures.py` adds a MEASURED/PUBLISHED-only reach matrix (`fig_reach_measured`, `reach_mp.*` numbers); abstract and §5.1 now quote it first. |
| Risk 4 (router) | Partly. "~5× larger" fixed; realistic routers named first; demotion is an AUTHOR-DECIDE; routing literature still TODO. |
| Risk 5 (coverage) | Fixed: abstract and §3 state scored vs unscored sub-areas (`\AV{subareas.scored}`); speech findings say ASR. |
| Risk 6 (speed tiers) | Fixed in text: abstract and §4.4 say where speed is measured, estimated or unavailable. |
| Risk 7 (validity) | Partly. Sensitivity S1–S5/S7 now computed by `figures.py` (Table in appendix); S6 relabelled as the frontier gap; matching precision, κ, pre-registration tag still TODO. |
| Risk 8 (relicensing) | Fixed in text: CC BY scoped to our contributions, third-party values keep source terms; per-source terms table TODO in appendix. |
| Overstated claims | All fixed in text except the pre-registration timestamp (TODO) and the rewrite claim in the disclosure (AUTHOR-REWRITE). |
| Anonymity | Julia-1 affiliation added as AUTHOR-VERIFY; comment stripping added to the submission checklist. |
| Page fit | License-mix figure moved to the appendix. Rest depends on the router decision. |
| Prose 1–10 | Applied. |
