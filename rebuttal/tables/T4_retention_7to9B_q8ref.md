7-9B text models measured against their Q8_0 file (a BF16 run does not fit the 16 GB runner). Kept separate from BF16-referenced rows; retention is on ARC-Challenge, HellaSwag and WinoGrande, not on IFEval.

| Model | File | Bits | Retained % of Q8_0 (chance-adjusted, mean of 3 tasks) | 95% CI | Mean KLD vs Q8_0 |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct | Q6_K | 6.56 | 101.2 | [96.4, 106.2] | 0.009 |
| Qwen2.5-7B-Instruct | Q5_K_M | 5.69 | 95.8 | [90.8, 100.5] | 0.013 |
| Qwen2.5-7B-Instruct | Q4_K_M | 4.89 | 98.4 | [91.8, 105.9] | 0.033 |
| Qwen2.5-7B-Instruct | IQ4_XS | 4.25 | 100.0 | [93.1, 108.1] | 0.041 |
| Qwen2.5-7B-Instruct | Q3_K_M | 3.91 | 98.5 | [90.9, 108.2] | 0.095 |
| Qwen2.5-7B-Instruct | IQ2_M | 2.7 | 85.1 | [76.2, 95.3] | 0.325 |
| Qwen2.5-7B-Instruct | Q2_K | 2.63 | 84.8 | [75.9, 94.3] | 0.285 |
| Qwen3-8B | Q6_K | 6.56 | 98.5 | [95.0, 102.0] | 0.011 |
| Qwen3-8B | Q5_K_M | 5.69 | 92.7 | [87.6, 97.4] | 0.015 |
| Qwen3-8B | Q4_K_M | 4.89 | 96.8 | [91.3, 102.4] | 0.034 |
| Qwen3-8B | IQ4_XS | 4.25 | 97.2 | [91.1, 103.5] | 0.041 |
| Qwen3-8B | Q3_K_M | 3.91 | 90.3 | [83.4, 96.4] | 0.098 |
| Qwen3-8B | IQ2_M | 2.7 | 91.3 | [83.3, 100.4] | 0.289 |
| Qwen3-8B | Q2_K | 2.63 | 77.5 | [69.7, 85.5] | 0.267 |
| Llama-3.1-8B-Instruct | Q6_K | 6.56 | 98.0 | [94.9, 101.0] | 0.005 |
| Llama-3.1-8B-Instruct | Q5_K_M | 5.69 | 100.8 | [97.8, 104.3] | 0.009 |
| Llama-3.1-8B-Instruct | Q4_K_M | 4.89 | 100.3 | [96.2, 104.9] | 0.023 |
| Llama-3.1-8B-Instruct | IQ4_XS | 4.25 | 99.1 | [94.3, 104.5] | 0.028 |
| Llama-3.1-8B-Instruct | Q3_K_M | 3.91 | 98.0 | [92.9, 103.1] | 0.070 |
| Llama-3.1-8B-Instruct | IQ2_M | 2.7 | 85.3 | [78.5, 92.4] | 0.284 |
| Llama-3.1-8B-Instruct | Q2_K | 2.63 | 86.7 | [80.0, 93.6] | 0.318 |
| Mistral-7B-Instruct-v0.3 | Q6_K | 6.56 | 100.7 | [97.2, 104.4] | 0.004 |
| Mistral-7B-Instruct-v0.3 | Q5_K_M | 5.69 | 98.9 | [96.0, 101.9] | 0.005 |
| Mistral-7B-Instruct-v0.3 | Q4_K_M | 4.89 | 99.4 | [95.9, 103.3] | 0.014 |
| Mistral-7B-Instruct-v0.3 | IQ4_XS | 4.25 | 99.9 | [95.5, 104.7] | 0.017 |
| Mistral-7B-Instruct-v0.3 | Q3_K_M | 3.91 | 102.5 | [97.5, 108.5] | 0.042 |
| Mistral-7B-Instruct-v0.3 | IQ2_M | 2.7 | 85.8 | [77.8, 94.5] | 1.097 |
| Mistral-7B-Instruct-v0.3 | Q2_K | 2.63 | 101.5 | [96.0, 107.9] | 0.140 |
