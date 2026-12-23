# Findings

| Question | Short answer | Folder |
|---|---|---|
| How many small models have an outside score? | 455 of 3,981 (11.4%) in the sources we read. Reading every other board we could match gives 20.1%. | [score-sources](score-sources/) |
| Do unscored models have a score somewhere else? | Most do: 71% of a sample of 200. 32% have one from an outside party. | [unscored-models-check](unscored-models-check/) |
| Are small models scored less often than larger ones? | Yes: 12.7% against 29.3% at the same popularity and area. | [coverage-by-size](coverage-by-size/) |
| Is the gap in scores growing? | It grew once, for language models. Elsewhere the data cannot tell. | [evidence-gap-over-time](evidence-gap-over-time/) |
| Do missing scores change which model is best? | Mostly we cannot tell: 11 of 17 tasks had no new model to compare. | [do-missing-scores-change-picks](do-missing-scores-change-picks/) |
| Is the scored version the one people run? | Often not. 31% of scored small models were scored in a version too large for the computer. | [scores-and-use](scores-and-use/) |
| How stable is a ranking? | The top model often ties with a much smaller one. | [ties-and-speed](ties-and-speed/), [ranking-robustness](ranking-robustness/) |
| How long does a best model stay best? | About 5 months while its benchmark is still used. | [turnover](turnover/) |
| How much does size matter? | It depends on the benchmark. | [size-and-benchmarks](size-and-benchmarks/) |
| What if larger models are added where none was scored? | On two of three tests, "the small model matches the best" no longer holds. | [larger-models-added](larger-models-added/) |
| Can a model's speed and memory be predicted? | Speed within a median of 17% on the CPU. Memory estimates are mostly too high, which is the safe side. | [speed-and-memory](speed-and-memory/) |
| Has anyone measured this coverage before? | We found no earlier study of the same quantity. | [prior-studies](prior-studies/) |

What did not hold is in [negative-results](../negative-results/README.md).
