<!-- Draft v0.1 (2026-11-30). Section 2 of the resource paper. Target: ICML 2027 main
track (Datasets / Evaluations / Benchmarks submission type), NeurIPS 2027 Evaluations &
Datasets as fallback. Anonymized: no author, repository or affiliation names. Every
citation key resolves to a row in docs/project-knowledge/11_related_work_notes.md; nothing
is cited that is not in those notes. Keys are informal (Author Year) until the .bib exists.
Section body is about 400 words excluding citation keys. -->

## 2 Related Work

**Leaderboards and evaluation platforms.** Public leaderboards each cover one modality and rank by raw benchmark numbers. Examples are the Open ASR Leaderboard (WER and RTFx for 86 systems on one data-center GPU) [Srivastav 2025], MTEB/MMTEB for embeddings [Muennighoff 2023; Enevoldsen 2025], VLMEvalKit for vision-language models [Duan 2024] and Chatbot Arena for chat [Chiang 2024]. HELM and LiveBench show that evaluations can be kept current [HELM 2022; White 2025; Chung 2025]. These platforms mix open and proprietary systems, carry little or no licence information, and say nothing about whether a model fits a given machine. Arena rankings are also distorted by selective disclosure, with open-weight models sampled less often [Singh 2025], and shift with the prompt slice a user cares about [Jung 2026]. A commercial index [Artificial Analysis 2026] spans more modalities, but measures speed only on hosted API endpoints and lists quantization as a known limitation.

**Quantization studies.** Many studies measure what quantization costs: broad PTQ evaluations [Li 2024; Jin 2024; Zhao 2025], long-context tasks [Mekala 2025], model scale from 1B to 405B [Lee 2025], and the GGUF formats people actually download [Kurt 2026; Song 2025; Singh 2026]. They agree that retention depends on size, method and task, that small models lose far more at 4 bits and below, and that perplexity is a poor proxy; an audit adds that retention is a property of each published file, not of a format [Patodiya 2026]. Each is a one-off, text-only study on one or two machines; the one quantization leaderboard we found focuses on int4 text models and reports no speed [Intel 2024].

**Hardware fit and on-device inference.** Measurement studies cover throughput and energy on phones, laptops, Apple silicon and consumer GPUs [Li 2025; Murthy 2024; Javat 2026; Yang 2026; Abstreiter 2026], and roofline models predict throughput from file metadata [Qiu 2026]. Open-source tools estimate whether a text LLM fits a user's machine and rank candidates by published scores [whichllm; llmfit]; neither documents quantization loss or licence filtering.

**Licences and openness.** Frameworks grade how open a release is [White 2024; Liesenfeld 2024; Artificial Analysis Openness Index], and audits show that hub licence labels drift between parents and derivatives and often lack the required text [Stalnaker 2026; Jewitt 2025; Jewitt 2026]. They grade openness, not what a deployer may legally do, and do not connect to performance. The closest combination we found ranks licence-eligible ASR models by accuracy, speed and size, for one modality and one snapshot [Bafail 2026].

**Gap.** No existing resource answers the deployment question jointly: which open-weight model, under which licence terms, at which quantization level, gives the most quality on a given compute tier, across modalities, kept current. Our atlas provides this as a versioned, monthly-refreshed dataset with explicit evidence levels.
