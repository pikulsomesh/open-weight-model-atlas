# What the full rebuild changes (2026-12-22)

Compared with the atlas on main on 2026-12-22.

## Leave the atlas: 178

173 helper repositories that the maintainer approved for removal (helper_repositories.md), and:

- `Mia-AiLab/Qwen3.8-27B-DFlash2-EXL3-5.0bpw`: no longer answers on the Hub; a draft head, not a full model
- `SebastianBodza/Kartoffel-TinyVoca`: renamed to SebastianBodza/Kartoffel-TinyVoca-Nano, which is listed
- `SebastianBodza/Kartoffel-TinyVoca-v0.4`: renamed to SebastianBodza/Kartoffel-TinyVoca-Small, which is listed
- `Shrijanagain/SPEED2-V0-0B7-CPT-SFT-fp8cpt`: renamed to Shrijanagain/Speed-2-Base
- `benthecarman/Qwen4-35B-A3B-uncensored`: renamed to spellbreak/Qwen4-35B-A3B-uncensored, which is listed

## Small to larger: 42

| Model | Size before | Size now |
|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 0.40B | 56.82B |
| Comfy-Org/Flux-1-Redux-Dev | 0.06B | 17.40B |
| DFloat11/Wan2.2-I2V-A14B-2-DF11 | 0.23B | 34.40B |
| DFloat11/Wan2.2-I2V-A14B-DF11 | 0.23B | 34.40B |
| DFloat11/Wan2.2-T2V-A14B-DF11 | 0.23B | 34.40B |
| DeSTA-ntu/DeSTA2.5-Audio-Llama-3.1-8B | 0.13B | 8.16B |
| FastVideo/FastVideo-FastH3-Trim-8-Step-NVFP4 | 0.89B | 30.40B |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 0.24B | 56.82B |
| MUG-V/MUG-V-inference | 1.42B | 15.60B |
| MiniMaxAI/MiniMax-Music3 | 2.43B | 11.10B |
| Noctaluna/Noct-Q-Anime-Uncensored-Qwen-Image-2.1 | 3.63B | 16.56B |
| OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview | 0.39B | 21.23B |
| ProGamerGov/qwen-360-diffusion | 1.32B | 28.90B |
| Qwen/Qwen2.5-Omni-7B | 8.93B | 10.73B |
| Veda-Sparse/Minimax-H3-R2VA-Veda-Preview | 0.14B | 67.70B |
| Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview | 0.14B | 67.70B |
| Video-Reason/VBVR-LTX2.3-diffsynth | 0.21B | 34.80B |
| Video-Reason/VBVR-Wan2.2-diffsynth | 0.31B | 34.40B |
| alimama-creative/FLUX.1-Turbo-Alpha | 0.35B | 17.20B |
| fixie-ai/ultravox-v0_4_1-llama-3_1-8b | 0.05B | 8.08B |
| fixie-ai/ultravox-v0_4_1-mistral-nemo | 0.05B | 12.30B |
| fixie-ai/ultravox-v0_5-llama-3_1-8b | 0.69B | 8.72B |
| fixie-ai/ultravox-v0_5-llama-3_3-70b | 0.70B | 71.25B |
| fixie-ai/ultravox-v0_6-gemma-3-27b | 0.69B | 28.12B |
| fixie-ai/ultravox-v0_6-llama-3_1-8b | 0.69B | 8.72B |
| fixie-ai/ultravox-v0_6-llama-3_3-70b | 0.70B | 71.25B |
| fixie-ai/ultravox-v0_6-qwen-3-32b | 0.69B | 33.45B |
| fixie-ai/ultravox-v0_7-glm-4_6 | 0.74B | 357.52B |
| fraserprice/Ternary-Bonsai-2-27B-vllm | 3.52B | 27.78B |
| htdong/Loopy | 0.04B | 34.40B |
| htdong/Wan-Alpha | 0.16B | 20.26B |
| htdong/Wan-Alpha-v2.0 | 0.16B | 20.26B |
| htdong/Wan-Alpha_ComfyUI | 0.41B | 20.26B |
| kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers | 3.18B | 13.77B |
| kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers | 3.18B | 13.20B |
| naver-ai/seoul-world-model | 2.06B | 10.50B |
| nihui-szyl/h3-ncnn | 0.01B | 67.70B |
| sinhal/SageV2-8B-LongContext-NSFW-RP | 0.17B | 8.03B |
| toxicdog/MOSS-Image-SFT-Turbo-INT8-ConvRot | 2.71B | 13.60B |
| wileewang/TransPixar | 0.13B | 10.50B |
| wraps/FLUX.2-klein-9B-Blitz-ComfyUI | 0.08B | 17.35B |
| xtuner/llava-internlm2-7b | 0.04B | 8.04B |

## Larger to small: 49

| Model | Size before | Size now |
|---|---|---|
| ACE-Music/acestep-v15-xl-base | 4.99B | 5.76B |
| ACE-Music/acestep-v15-xl-base-diffusers | 4.17B | 5.75B |
| ACE-Music/acestep-v15-xl-sft | 4.99B | 5.76B |
| ACE-Music/acestep-v15-xl-sft-diffusers | 4.17B | 5.75B |
| ACE-Music/acestep-v15-xl-turbo | 4.99B | 5.76B |
| ACE-Music/acestep-v15-xl-turbo-diffusers | 4.17B | 5.54B |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP | 9.65B | 9.65B |
| Efficient-Large-Model/Sana_1600M_1024px_diffusers | 7.46B | 4.84B |
| Efficient-Large-Model/Sana_600M_512px_diffusers | 6.45B | 3.83B |
| FluidInference/diar-streaming-sortformer-coreml | 5.66B | 2.11B |
| Kling-Keye-Official/Thyme-RL | 8.29B | 8.29B |
| Lasorco/lametta | 18.13B | 1.07B |
| Minthy/RouWei-0.8 | 25.25B | 3.47B |
| Misha24-10/F5-TTS_RUSSIAN | 5.39B | 2.02B |
| OneThink/OneThinker-SFT-Qwen3-8B | 8.77B | 8.77B |
| Remek/basal-2.0-4.5B | 4.76B | 4.76B |
| ResembleAI/chatterbox | 5.34B | 2.13B |
| RunDiffusion/Juggernaut-X-v10 | 6.94B | 3.47B |
| RunDiffusion/Juggernaut-XI-v11 | 6.94B | 3.47B |
| RunDiffusion/Juggernaut-XL-Lightning | 6.94B | 3.47B |
| RunDiffusion/Juggernaut-XL-v8 | 6.94B | 3.47B |
| SeeSee21/AniSee | 9.09B | 2.82B |
| VaidhyaMegha/Shoonya | 6.63B | 3.42B |
| allenai/WildDet3D | 7.10B | 2.37B |
| aranemini/central-kurdish-tts | 8.09B | 2.70B |
| argmaxinc/whisperkit-coreml | 15.34B | 5.14B |
| asp-prototyping/MegaBeam-Mistral-7B-512k | 7.24B | 7.24B |
| chatrlabs/ChatrXL-Uncensored | 6.94B | 3.47B |
| cyberdelia/CyberIllustrious | 55.67B | 3.47B |
| dataautogpt3/ProteusV0.3 | 6.94B | 3.47B |
| emperorofrome/Gmcoder | 9.41B | 9.41B |
| haffner/Maestro1-9B-Heretic | 8.77B | 8.77B |
| ltg/normistral-7b-warm | 7.25B | 7.25B |
| meituan-longcat/LongCat-AudioDiT2-AR-2.5B | 11.87B | 2.50B |
| meituan-longcat/LongCat-AudioDiT2-NAR-3.5B | 15.34B | 3.50B |
| microsoft/Orca-2-7b | 13.48B | 7.00B |
| microsoft/llava-med-v1.5-mistral-7b | 7.57B | 7.57B |
| microsoft/wavecoder-ultra-6.7b | 13.48B | 6.70B |
| mistralai/Voxtral-Mini-4B-Realtime-2602 | 4.43B | 4.43B |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic | 4.43B | 4.43B |
| monkeyslikebananas/Qwen3-VL-8B-NSFW-Caption-V4.5 | 8.77B | 8.77B |
| nvidia/EGM-8B | 8.77B | 8.77B |
| stabilityai/stable-audio-3-optimized | 11.63B | 2.60B |
| stabilityai/stablelm-tuned-alpha-7b | 15.87B | 7.00B |
| stephenlzc/dolphin-llama3-zh-cn-uncensored | 8.03B | 8.03B |
| unsloth/gemma-4-E2B-it-qat-q4_0-unquantized | 5.10B | 5.10B |
| webbrain-one/WebBrain-LingLoop-2-8B-A1.3B | 7.65B | 7.65B |
| xiaolxl/GuoFeng4_XL | 10.41B | 3.47B |
| yisol/IDM-VTON | 8.20B | 7.30B |
