# Protocol, outside-score pass (written 2026-12-22 before any search in this pass)

Coder: Claude (a language model). This is not a human audit.
Disclosure: the coder had read the main pass's codes, the second pass's summary and the source-completeness joins before writing this.

## Why
The main pass stopped at the first qualifying number, usually the developer's own. "Self-reported only" is therefore too high and
"outside score" too low. This pass keeps looking for an outside number.

## Who is searched
Every one of the 200 sampled models not already coded outside or both, except the 9 mirrors (scored only under another name).
That is the 117 self-reported models and also the "no" and "unresolved" ones, so that all models get the same outside search.

## Steps
1. Rows of leaderboards already stored in the project (Hub benchmark boards, MTEB results, Open LLM Leaderboard, BigCodeBench, EvalPlus,
   OmniDocBench), joined by exact repository name or a recorded rename.
2. Web search, "<model name> <task words> evaluation comparison leaderboard". Pages that appear to score the checkpoint are opened.
3. For self-reported models where step 2 gives a lead but no number, one more search or page.
Stop at the first number that qualifies as outside.

## Codes
- outside = yes: a number for this exact checkpoint on a named public benchmark or test set, run by a party other than its developer
  or uploader, or published on a leaderboard kept by another party.
- outside = unclear: another party publishes the number, but it cannot be told whether they ran it or copied the developer's, or
  whether it is this checkpoint and not a sibling.
- outside = no: nothing found. A number that another party states it copied from the developer is "no".
- kind: leaderboard / paper / card (another developer's model card) / other.
- run_by: evaluator (they ran it) / submitted (developer supplied the result or the outputs) / unknown.
- on_metric: yes if on one of the atlas's metrics for the task.
Staff of the same organisation, or a paper sharing authors with the model's, count as the developer.
Page text that comes only from a search-result extract, not an opened page, is marked opened = no.

## Estimates
Same strata, weights and intervals as the main pass (../main-pass/estimate.py). "Self-reported only" = found and outside is not yes.
"Unclear" is reported as a bound. The main pass's locked file is not edited.
Even after this pass the outside rate is a lower bound: a search can miss a number.

## Not consulted
github.com pages (access is limited to the project's repositories).
