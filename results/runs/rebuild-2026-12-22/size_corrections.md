# Models whose size in the atlas was wrong (checked 2026-12-22)

The Hub's parameter count covers only the files in a repository. For adapters, audio front ends and packed files that is a small part of what has to run.

## Leave the small-model group (over 10B in full)

| Model | Size shown today | Real size | Why |
|---|---|---|---|
| fixie-ai/ultravox-v0_4_1-mistral-nemo | 0.05B | 12.3B | Audio front end; needs Mistral Nemo |
| fixie-ai/ultravox-v0_5-llama-3_3-70b | 0.70B | 71.3B | Audio front end; needs Llama 3.3 70B |
| fixie-ai/ultravox-v0_6-llama-3_3-70b | 0.70B | 71.3B | Audio front end; needs Llama 3.3 70B |
| fixie-ai/ultravox-v0_6-gemma-3-27b | 0.69B | 28.1B | Audio front end; needs Gemma 3 27B |
| fixie-ai/ultravox-v0_6-qwen-3-32b | 0.69B | 33.5B | Audio front end; needs Qwen3 32B |
| fixie-ai/ultravox-v0_7-glm-4_6 | 0.74B | 357.5B | Audio front end; needs GLM 4.6 |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 0.40B | 56.8B | Count covers one small file |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 0.24B | 56.8B | Count covers one small file |
| fraserprice/Ternary-Bonsai-2-27B-vllm | 3.52B | 27.8B | Packed weights |

Qwen/Qwen2.5-Omni-7B (8.9B today, 10.7B in full) was decided separately: it now counts in full, so it left the small group.

## Leave it unless a compressed file that fits 16 GB is found (4B to 10B)

| Model | Size shown today | Real size | Why |
|---|---|---|---|
| fixie-ai/ultravox-v0_4_1-llama-3_1-8b | 0.05B | 8.1B | Audio front end; needs Llama 3.1 8B |
| fixie-ai/ultravox-v0_5-llama-3_1-8b | 0.69B | 8.7B | Audio front end; needs Llama 3.1 8B |
| fixie-ai/ultravox-v0_6-llama-3_1-8b | 0.69B | 8.7B | Audio front end; needs Llama 3.1 8B |
| DeSTA-ntu/DeSTA2.5-Audio-Llama-3.1-8B | 0.13B | 8.2B | Audio front end; needs Llama 3.1 8B |
| xtuner/llava-internlm2-7b | 0.04B | 8.0B | Adapter; needs InternLM2 7B |
| LittleBitLLM/littlebit-qwen3-8b-0.55bpw | 1.37B | 8.2B | Packed weights |
| wraps/FLUX.2-klein-9B-Blitz-ComfyUI | 0.08B | 9.1B | Count covers one small file |
| jica98/qwen3.5-4B-super-coder | 0.04B | 4.7B | Count covers the adapter |
| sinhal/SageV2-8B-LongContext-NSFW-RP | 0.17B | 8.0B | Count covers the adapter |

## Stay small with a corrected size

ultravox-v0_5-llama-3_2-1b (0.68B to 1.9B), SmolVLM-Instruct-DPO (0.05B to 2.2B), FLUX.2-klein-4b-nvfp4 (1.2B to 3.9B), the two scored AnimateDiff motion modules (0.4B to 1.3B), bitnet-b1.58-2B-4T (0.85B to 2.4B).

## Already outside the group, size corrected

SC117/Qwen4-35B-A3B-abliterated-Basalt, the Qwen4-35B-A3B Swift distill by jadaspecialist, orcarouter/OrcaSAQ-2-27B, two uncensored NemoChonk Nano 95B copies, and the EXL3 copies of Qwen4-35B-A3B and NemoChonk Flash.
