# Router pilot results

## Routing accuracy

Machine: AMD EPYC 9V74 80-Core Processor (4 vCPU)

*blind*: router sees only the prompt and picks one of 15 sub-areas. *area_known*: modality is given (as a front end knows from attachments) and the router picks the sub-area inside it.

| Router | Mode | Setting | Hand-written (n=63) | GSM8K | HumanEval | Median ms/decision |
|---|---|---|---|---|---|---|
| embed | flat | area_known | 0.67 (0.54–0.77) | 0.98 (0.95–0.99) | 0.04 (0.02–0.08) | 16.6 |
| embed | flat | blind | 0.54 (0.42–0.66) | 0.10 (0.06–0.14) | 0.02 (0.01–0.05) | 17.0 |
| embed-trained | flat | area_known | 0.51 (0.39–0.63) | 0.99 (0.97–1.00) | 0.93 (0.88–0.96) | 17.3 |
| embed-trained | flat | blind | 0.30 (0.20–0.42) | 0.99 (0.97–1.00) | 0.93 (0.88–0.96) | 17.7 |
| julia | flat | area_known | 0.44 (0.33–0.57) | 0.00 (0.00–0.02) | 0.99 (0.96–1.00) | 218.7 |
| julia | flat | blind | 0.44 (0.33–0.57) | 0.00 (0.00–0.02) | 0.96 (0.91–0.98) | 333.9 |
| julia | hierarchical | area_known | 0.44 (0.33–0.57) | 0.00 (0.00–0.02) | 0.99 (0.96–1.00) | 211.5 |
| julia | hierarchical | blind | 0.21 (0.12–0.32) | 0.00 (0.00–0.02) | 0.08 (0.05–0.13) | 324.8 |
| julia | noul | area_known | 0.38 (0.27–0.50) | 0.20 (0.15–0.26) | 0.02 (0.01–0.05) | 441.9 |
| julia | noul | blind | 0.06 (0.02–0.15) | 0.03 (0.01–0.06) | 0.00 (0.00–0.02) | 1383.4 |
| keyword | flat | area_known | 0.57 (0.45–0.69) | 0.88 (0.82–0.91) | 1.00 (0.98–1.00) | 0.0 |
| keyword | flat | blind | 0.51 (0.39–0.63) | 0.88 (0.82–0.91) | 1.00 (0.98–1.00) | 0.0 |
| llm-0.5b | flat | area_known | 0.48 (0.36–0.60) | 0.06 (0.03–0.10) | 0.35 (0.28–0.42) | 370.8 |
| llm-0.5b | flat | blind | 0.24 (0.15–0.36) | 0.10 (0.07–0.15) | 0.13 (0.09–0.19) | 388.8 |

Router load times (s): julia 6.61, embed 18.79, embed_trained 24.37, llm_router 0.48.

Julia-1 prompt-format probe on the hand-written set, blind (best row is used for all Julia-1 rows; GSM8K/HumanEval were not used to pick it):

| Option wording | Instruction | Mode | Accuracy |
|---|---|---|---|
| taxonomy | Which kind of model should handle this request? | flat | 0.032 |
| taxonomy | Which kind of model should handle this request? | hierarchical | 0.048 |
| taxonomy | Which kind of model should handle this request? | noul | 0.095 |
| taxonomy | Which team should handle this request? | flat | 0.032 |
| taxonomy | Which team should handle this request? | hierarchical | 0.063 |
| taxonomy | Which team should handle this request? | noul | 0.095 |
| taxonomy | What is the user asking for? | flat | 0.032 |
| taxonomy | What is the user asking for? | hierarchical | 0.095 |
| taxonomy | What is the user asking for? | noul | 0.095 |
| request | Which kind of model should handle this request? | flat | 0.429 |
| request | Which kind of model should handle this request? | hierarchical | 0.206 |
| request | Which kind of model should handle this request? | noul | 0.063 |
| request | Which team should handle this request? | flat | 0.444 |
| request | Which team should handle this request? | hierarchical | 0.206 |
| request | Which team should handle this request? | noul | 0.063 |
| request | What is the user asking for? | flat | 0.444 |
| request | What is the user asking for? | hierarchical | 0.175 |
| request | What is the user asking for? | noul | 0.063 |
| examples | Which kind of model should handle this request? | flat | 0.222 |
| examples | Which kind of model should handle this request? | hierarchical | 0.190 |
| examples | Which kind of model should handle this request? | noul | 0.143 |
| examples | Which team should handle this request? | flat | 0.270 |
| examples | Which team should handle this request? | hierarchical | 0.190 |
| examples | Which team should handle this request? | noul | 0.143 |
| examples | What is the user asking for? | flat | 0.254 |
| examples | What is the user asking for? | hierarchical | 0.190 |
| examples | What is the user asking for? | noul | 0.143 |

Misroutes on the hand-written set (julia/flat/blind):

- imagegen.editing → text.chat: edit-01, edit-02
- imagegen.t2i → text.chat: t2i-01
- retrieval.embeddings → text.chat: emb-03
- retrieval.embeddings → text.coding: emb-02
- retrieval.reranking → retrieval.embeddings: rr-02
- speech.asr → text.chat: asr-02
- speech.s2s → text.chat: s2s-02
- speech.tts → speech.asr: tts-02
- speech.tts → speech.s2s: tts-03
- speech.tts → text.chat: tts-01
- speech.voice_cloning → speech.s2s: vc-01, vc-02
- text.chat → text.coding: chat-03, chat-09
- text.coding → text.chat: code-05
- text.reasoning → text.chat: rsn-05, rsn-08
- text.reasoning → text.coding: rsn-01, rsn-02, rsn-03, rsn-04, rsn-06, rsn-07
- text.summarization → text.chat: sum-01, sum-05, sum-07
- text.summarization → text.coding: sum-02, sum-03, sum-04, sum-06, sum-08
- vision.ocr_document → text.chat: ocr-03
- vision.reasoning → text.chat: vr-02
- vision.vqa → text.chat: vqa-01

## Task quality per model

| Model | Task | n | Accuracy (95% CI) | Resident GB | Wall min |
|---|---|---|---|---|---|
| qwen25_1p5b_instruct | gsm8k | 200 | 0.705 (0.638–0.764) | 4.17 | 37 |
| qwen25_1p5b_instruct | humaneval | 164 | 0.555 (0.478–0.629) | 3.48 | 12 |
| qwen25_7b_instruct | gsm8k | 200 | 0.915 (0.868–0.946) | 12.64 | 171 |
| qwen25_7b_instruct | humaneval | 164 | 0.805 (0.738–0.858) | 11.73 | 97 |
| qwen25_coder_1p5b | gsm8k | 200 | 0.625 (0.556–0.689) | 4.33 | 27 |
| qwen25_coder_1p5b | humaneval | 164 | 0.707 (0.634–0.772) | 3.75 | 25 |
| qwen25_coder_7b | gsm8k | 200 | 0.905 (0.856–0.938) | 12.84 | 162 |
| qwen25_coder_7b | humaneval | 164 | 0.872 (0.812–0.915) | 11.63 | 111 |
| qwen25_math_1p5b | gsm8k | 200 | 0.845 (0.788–0.889) | 4.15 | 34 |
| qwen25_math_1p5b | humaneval | 164 | 0.268 (0.206–0.341) | 5.33 | 41 |
| qwen25_math_7b | gsm8k | 200 | 0.955 (0.917–0.976) | 12.86 | 155 |
| qwen25_math_7b | humaneval | 164 | 0.360 (0.290–0.436) | 15.24 | 194 |
| qwen25_omni_7b | gsm8k | 200 | 0.885 (0.833–0.922) | 12.72 | 124 |
| qwen25_omni_7b | humaneval | 164 | 0.787 (0.718–0.842) | 11.63 | 94 |

## System comparison on the mixed set (GSM8K + HumanEval items pooled)

n = 364 items. Routed systems use the first model in the sub-area's chain; a prompt routed to a sub-area with no text model counts as wrong.

| System | Accuracy (95% CI) | Δ vs 7B generalist (95% paired bootstrap CI) |
|---|---|---|
| oracle-routed specialists (1.5B each) | 0.783 (0.738–0.822) | -0.082 (-0.124 to -0.041) |
| generalist 1.5B (same size) | 0.637 (0.587–0.685) | -0.228 (-0.277 to -0.179) |
| generalist 7B (always loaded) | 0.865 (0.826–0.897) | +0.000 (+0.000 to +0.000) |
| any-to-any generalist Omni-7B (always loaded) | 0.841 (0.800–0.875) | -0.025 (-0.060 to +0.014) |
| oracle-routed specialists (7B each) | 0.918 (0.885–0.942) | +0.052 (+0.019 to +0.085) |
| embed/flat/area_known-routed specialists | 0.673 (0.623–0.719) | -0.192 (-0.242 to -0.146) |
| embed/flat/blind-routed specialists | 0.181 (0.145–0.224) | -0.684 (-0.734 to -0.635) |
| embed-trained/flat/area_known-routed specialists | 0.780 (0.735–0.820) | -0.085 (-0.126 to -0.044) |
| embed-trained/flat/area_known-routed specialists (7B each) | 0.915 (0.882–0.939) | +0.049 (+0.016 to +0.082) |
| embed-trained/flat/blind-routed specialists | 0.780 (0.735–0.820) | -0.085 (-0.126 to -0.044) |
| embed-trained/flat/blind-routed specialists (7B each) | 0.915 (0.882–0.939) | +0.049 (+0.016 to +0.082) |
| julia/flat/area_known-routed specialists | 0.687 (0.637–0.732) | -0.179 (-0.228 to -0.129) |
| julia/flat/area_known-routed specialists (7B each) | 0.893 (0.857–0.921) | +0.027 (-0.003 to +0.058) |
| julia/flat/blind-routed specialists | 0.604 (0.553–0.653) | -0.261 (-0.316 to -0.206) |
| julia/flat/blind-routed specialists (7B each) | 0.775 (0.729–0.815) | -0.091 (-0.137 to -0.047) |
| julia/hierarchical/area_known-routed specialists | 0.687 (0.637–0.732) | -0.179 (-0.228 to -0.129) |
| julia/hierarchical/area_known-routed specialists (7B each) | 0.893 (0.857–0.921) | +0.027 (-0.003 to +0.058) |
| julia/hierarchical/blind-routed specialists | 0.115 (0.087–0.152) | -0.750 (-0.794 to -0.706) |
| julia/hierarchical/blind-routed specialists (7B each) | 0.157 (0.123–0.197) | -0.709 (-0.755 to -0.662) |
| julia/noul/area_known-routed specialists | 0.626 (0.576–0.675) | -0.239 (-0.288 to -0.187) |
| julia/noul/area_known-routed specialists (7B each) | 0.786 (0.741–0.825) | -0.080 (-0.110 to -0.049) |
| julia/noul/blind-routed specialists | 0.080 (0.056–0.112) | -0.786 (-0.827 to -0.742) |
| julia/noul/blind-routed specialists (7B each) | 0.088 (0.063–0.121) | -0.777 (-0.819 to -0.734) |
| keyword/flat/area_known-routed specialists | 0.769 (0.723–0.810) | -0.096 (-0.140 to -0.055) |
| keyword/flat/area_known-routed specialists (7B each) | 0.915 (0.882–0.939) | +0.049 (+0.016 to +0.082) |
| keyword/flat/blind-routed specialists | 0.769 (0.723–0.810) | -0.096 (-0.140 to -0.055) |
| keyword/flat/blind-routed specialists (7B each) | 0.915 (0.882–0.939) | +0.049 (+0.016 to +0.082) |
| llm-0.5b/flat/area_known-routed specialists | 0.643 (0.592–0.690) | -0.223 (-0.272 to -0.173) |
| llm-0.5b/flat/blind-routed specialists | 0.618 (0.567–0.667) | -0.247 (-0.299 to -0.198) |

## Load and swap latency

Machine: AMD EPYC 9V45 96-Core Processor (4 vCPU, 16.76 GB)

| Model | GGUF GB | Cold load s (median) | Warm load s | TTFT s (warm) | Decode tok/s | Resident GB |
|---|---|---|---|---|---|---|
| qwen25_1p5b_instruct | 1.12 | 3.48 | 0.99 | 0.22 | 37.3 | 1.95 |
| qwen25_coder_1p5b | 1.12 | 3.43 | 0.94 | 0.22 | 37.1 | 1.95 |
| qwen25_math_1p5b | 0.99 | 3.11 | 0.94 | 0.23 | 35.7 | 1.81 |
| qwen25_7b_instruct | 4.68 | 14.18 | 3.23 | 0.99 | 8.4 | 8.06 |

Julia-1 load in a fresh process: cold 10.20 s, warm 7.65 s (median of 3).

Mixed 12-request session (interleaved chat / reasoning / coding / summarization, 256 max new tokens):

| Strategy | First token from submit, median s (p90) | Full answer, median s (p90) | Max model GB resident |
|---|---|---|---|
| big_resident | 1.35 (2.63) | 31.09 (33.63) | 8.24 |
| ondemand_warm | 1.43 (1.82) | 7.34 (9.01) | 1.96 |
| ondemand_cold | 4.00 (4.25) | 10.18 (11.58) | 1.96 |
| lru1 | 0.82 (1.59) | 6.52 (9.01) | 1.99 |

## Cross-modal arm: specialists vs any-to-any generalist

ASR = LibriSpeech test-clean, corpus WER (lower is better). DocVQA = validation, ANLS (higher is better). 95% CIs by bootstrap over items (2,000 resamples).

| Task | Model | Role | n | Metric (95% CI) | Δ vs generalist (95% paired CI) | Resident GB | Errors |
|---|---|---|---|---|---|---|---|
| asr | qwen25_omni_7b | generalist | 200 | wer 0.208 (0.142–0.311) | n/a | 15.46 | 0 |
| asr | qwen3_asr_0p6b | specialist | 200 | wer 0.019 (0.015–0.024) | -0.189 (-0.296 to -0.122) | 5.97 | 0 |
| docvqa | internvl3_2b | specialist | 200 | anls 0.868 (0.823–0.909) | n/a | 8.58 | 0 |
| docvqa | qwen25_omni_7b | generalist | 180 | anls 0.931 (0.893–0.964) | n/a | 13.66 | 0 |
| docvqa | smolvlm2_2p2b | specialist | 200 | anls 0.788 (0.732–0.843) | n/a | 12.82 | 0 |

