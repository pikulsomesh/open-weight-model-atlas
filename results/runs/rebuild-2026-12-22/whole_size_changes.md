# Models that change group when a model counts everything it needs to run

2026-12-22. Rule approved by the maintainer the same day. Sizes in billions of parameters. Totals are estimates built from the size of each part, and the parts are listed for each model in whole_sizes.csv.

## Leave the small group (over 10B in total), stay in the atlas as larger models

### Music (1)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [MiniMaxAI/MiniMax-Music3](https://huggingface.co/MiniMaxAI/MiniMax-Music3) | 2.43 | 11.1 | language models 8B and 0.6B, denoiser 2.4B, VAE decoder 0.12B |

### Text to image (6)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [toxicdog/MOSS-Image-SFT-Turbo-INT8-ConvRot](https://huggingface.co/toxicdog/MOSS-Image-SFT-Turbo-INT8-ConvRot) | 2.71 | 13.6 | denoiser 5.1B (8-bit file), text encoder 8.4B, VAE 0.12B |
| [Noctaluna/Noct-Q-Anime-Uncensored-Qwen-Image-2.1](https://huggingface.co/Noctaluna/Noct-Q-Anime-Uncensored-Qwen-Image-2.1) | 3.63 | 16.6 | denoiser 7.1B (8-bit file), text encoder 8.8B, VAE 0.68B |
| [alimama-creative/FLUX.1-Turbo-Alpha](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha) | 0.35 | 17.2 | adapter 0.35B, FLUX.1-dev denoiser 11.9B, T5-XXL 4.8B, CLIP-L 0.12B, VAE 0.08B |
| [wraps/FLUX.2-klein-9B-Blitz-ComfyUI](https://huggingface.co/wraps/FLUX.2-klein-9B-Blitz-ComfyUI) | 0.08 | 17.4 | denoiser 9.1B, text encoder 8.2B, VAE 0.08B |
| [Comfy-Org/Flux-1-Redux-Dev](https://huggingface.co/Comfy-Org/Flux-1-Redux-Dev) | 0.07 | 17.4 | image adapter 0.06B, image encoder 0.4B, FLUX.1-dev denoiser 11.9B, T5-XXL 4.8B, CLIP-L 0.12B, VAE 0.08B |
| [ProGamerGov/qwen-360-diffusion](https://huggingface.co/ProGamerGov/qwen-360-diffusion) | 1.32 | 28.9 | adapter on Qwen-Image: denoiser 20.4B, text encoder 8.3B, VAE 0.13B |

### Image to video (9)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [naver-ai/seoul-world-model](https://huggingface.co/naver-ai/seoul-world-model) | 2.06 | 10.5 | denoiser 2.1B, Cosmos-Reason1-7B text encoder 8.3B, VAE 0.13B |
| [kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) | 3.18 | 13.2 | text encoder 8.3B, denoiser 3.2B, audio vae 0.86B, VAE 0.49B, vocoder 0.24B, second text encoder 0.12B |
| [kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers) | 3.18 | 13.8 | text encoder 8.3B, denoiser 3.8B, audio vae 0.86B, VAE 0.49B, vocoder 0.24B, second text encoder 0.12B |
| [MUG-V/MUG-V-inference](https://huggingface.co/MUG-V/MUG-V-inference) | 1.42 | 15.6 | denoiser about 10.9B, T5-XXL text encoder 4.8B |
| [DFloat11/Wan2.2-I2V-A14B-2-DF11](https://huggingface.co/DFloat11/Wan2.2-I2V-A14B-2-DF11) | 0.23 | 34.4 | two Wan2.2 denoisers 14.3B each, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [DFloat11/Wan2.2-I2V-A14B-DF11](https://huggingface.co/DFloat11/Wan2.2-I2V-A14B-DF11) | 0.23 | 34.4 | two Wan2.2 denoisers 14.3B each, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [Video-Reason/VBVR-Wan2.2-diffsynth](https://huggingface.co/Video-Reason/VBVR-Wan2.2-diffsynth) | 0.31 | 34.4 | two Wan2.2 denoisers 14.3B each, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [Video-Reason/VBVR-LTX2.3-diffsynth](https://huggingface.co/Video-Reason/VBVR-LTX2.3-diffsynth) | 0.21 | 34.8 | adapter 0.2B on LTX-2.3: denoiser 19B, text encoder 12B, connectors and VAEs 3.7B |
| [nihui-szyl/h3-ncnn](https://huggingface.co/nihui-szyl/h3-ncnn) | 0.01 | 67.7 | MiniMax-H3 denoiser 33B, text encoder 33B, VAE 1.2B |

### Text to video (9)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [wileewang/TransPixar](https://huggingface.co/wileewang/TransPixar) | 0.13 | 10.5 | adapter 0.13B, CogVideoX-5B denoiser 5.6B, T5-XXL 4.8B |
| [htdong/Wan-Alpha](https://huggingface.co/htdong/Wan-Alpha) | 0.16 | 20.3 | adapter 0.16B, Wan2.1 denoiser 14.3B, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [htdong/Wan-Alpha-v2.0](https://huggingface.co/htdong/Wan-Alpha-v2.0) | 0.16 | 20.3 | adapter 0.16B, Wan2.1 denoiser 14.3B, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [htdong/Wan-Alpha_ComfyUI](https://huggingface.co/htdong/Wan-Alpha_ComfyUI) | 0.41 | 20.3 | adapter 0.16B, Wan2.1 denoiser 14.3B, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [FastVideo/FastVideo-FastH3-Trim-8-Step-NVFP4](https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-8-Step-NVFP4) | 0.89 | 30.4 | denoiser 18.7B (packed 4-bit file), text encoder 8.2B, VAE 3.2B, audio VAE 0.3B |
| [DFloat11/Wan2.2-T2V-A14B-DF11](https://huggingface.co/DFloat11/Wan2.2-T2V-A14B-DF11) | 0.23 | 34.4 | two Wan2.2 denoisers 14.3B each, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [htdong/Loopy](https://huggingface.co/htdong/Loopy) | 0.04 | 34.4 | two Wan2.2 denoisers 14.3B each, UMT5-XXL text encoder 5.7B, VAE 0.13B |
| [Veda-Sparse/Minimax-H3-R2VA-Veda-Preview](https://huggingface.co/Veda-Sparse/Minimax-H3-R2VA-Veda-Preview) | 0.14 | 67.7 | MiniMax-H3 denoiser 33B, text encoder 33B, VAE 1.2B |
| [Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview](https://huggingface.co/Veda-Sparse/Minimax-H3-T2VA-Veda-8NFE-600Step-Preview) | 0.14 | 67.7 | MiniMax-H3 denoiser 33B, text encoder 33B, VAE 1.2B |

None of these has a benchmark score, so no best small model changes because of this rule.

## Join the small group

Their size was too high before, because 32-bit files were counted as if they held twice the parameters, or because the 16 GB test loaded every part at once.

### Music (6)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [ACE-Music/acestep-v15-xl-turbo-diffusers](https://huggingface.co/ACE-Music/acestep-v15-xl-turbo-diffusers) | 4.17 | 5.5 | denoiser 4.2B, condition encoder 0.61B, text encoder 0.60B, VAE 0.17B |
| [ACE-Music/acestep-v15-xl-base-diffusers](https://huggingface.co/ACE-Music/acestep-v15-xl-base-diffusers) | 4.17 | 5.8 | denoiser 4.2B, condition encoder 0.61B, text encoder 0.60B, VAE 0.17B, audio tokenizer 0.11B, audio token detokenizer 0.11B |
| [ACE-Music/acestep-v15-xl-sft-diffusers](https://huggingface.co/ACE-Music/acestep-v15-xl-sft-diffusers) | 4.17 | 5.8 | denoiser 4.2B, condition encoder 0.61B, text encoder 0.60B, VAE 0.17B, audio tokenizer 0.11B, audio token detokenizer 0.11B |
| [ACE-Music/acestep-v15-xl-base](https://huggingface.co/ACE-Music/acestep-v15-xl-base) | 4.99 | 5.8 | denoiser 5.0B, text encoder 0.6B, VAE 0.17B |
| [ACE-Music/acestep-v15-xl-sft](https://huggingface.co/ACE-Music/acestep-v15-xl-sft) | 4.99 | 5.8 | denoiser 5.0B, text encoder 0.6B, VAE 0.17B |
| [ACE-Music/acestep-v15-xl-turbo](https://huggingface.co/ACE-Music/acestep-v15-xl-turbo) | 4.99 | 5.8 | denoiser 5.0B, text encoder 0.6B, VAE 0.17B |

### Text to image (7)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [dataautogpt3/ProteusV0.3](https://huggingface.co/dataautogpt3/ProteusV0.3) | 6.94 | 3.5 | denoiser 2.6B, second text encoder 0.69B, text encoder 0.12B, VAE 0.08B |
| [RunDiffusion/Juggernaut-X-v10](https://huggingface.co/RunDiffusion/Juggernaut-X-v10) | 6.94 | 3.5 | denoiser 2.6B, second text encoder 0.69B, text encoder 0.12B, VAE 0.08B |
| [RunDiffusion/Juggernaut-XI-v11](https://huggingface.co/RunDiffusion/Juggernaut-XI-v11) | 6.94 | 3.5 | denoiser 2.6B, second text encoder 0.69B, text encoder 0.12B, VAE 0.08B |
| [RunDiffusion/Juggernaut-XL-Lightning](https://huggingface.co/RunDiffusion/Juggernaut-XL-Lightning) | 6.94 | 3.5 | denoiser 2.6B, second text encoder 0.69B, text encoder 0.12B, VAE 0.08B |
| [RunDiffusion/Juggernaut-XL-v8](https://huggingface.co/RunDiffusion/Juggernaut-XL-v8) | 6.94 | 3.5 | denoiser 2.6B, second text encoder 0.69B, text encoder 0.12B, VAE 0.08B |
| [Efficient-Large-Model/Sana_600M_512px_diffusers](https://huggingface.co/Efficient-Large-Model/Sana_600M_512px_diffusers) | 6.45 | 3.8 | text encoder 2.6B, VAE 0.62B, denoiser 0.59B |
| [Efficient-Large-Model/Sana_1600M_1024px_diffusers](https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px_diffusers) | 7.46 | 4.8 | text encoder 2.6B, denoiser 1.6B, VAE 0.62B |

### Image editing (1)

| Model | Size today | Whole size | Counted |
|---|---|---|---|
| [yisol/IDM-VTON](https://huggingface.co/yisol/IDM-VTON) | 8.20 | 7.3 | two SDXL-sized denoisers 2.6B each, image encoder 1.3B, text encoders 0.8B, VAE 0.08B |

## The 16 GB rule for models of 4 to 10B

A model of 4 to 10B is small only if it runs on a 4-core computer with 16 GB. Image, video and music models load their text encoder first, free it, and then load the main network, so the test now uses the larger of the two steps. FLUX.2-klein-4B, Wan2.1-T2V-1.3B and LTX-Video all ran this way on our 16 GB test machine. With this test, no model of 4 to 10B leaves the small group.

## Not confirmed

For these models the page does not say which other parts are needed, so their size stays as it is today:

- declare-lab/JAM-0.5 (1.07B): text encoder and VAE not confirmed
- HeartMuLa/HeartMuLa-oss-3B (3.94B): needs HeartCodec, whose size the card does not give
- HeartMuLa/HeartMuLa-oss-3B-happy-new-year (3.94B): needs HeartCodec, whose size the card does not give
- HeartMuLa/HeartMuLa-RL-oss-3B-20260123 (3.94B): needs HeartCodec, whose size the card does not give
- HKUSTAudio/AudioX-MAF (3.26B): text and video encoders not confirmed
- m-a-p/YuE2-3B (3.63B): audio codec not confirmed
- magenta-community/magenta-realtime-2-small (0.28B): audio codec not confirmed
- lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B (3.21B): two precisions of one file; VAE 0.08B not counted
- data-archetype/dflow_2b (2.13B): VAE not confirmed
- jdh-algo/JoyHallo-v1 (2.37B): Stable Diffusion parts not confirmed
- jdh-algo/JoyVASA (0.21B): renderer not counted
- lucidml/gta (1.70B): not confirmed
- nvidia/Cosmos-H-Surgical-Simulator (2.13B): driven by robot motion, not text; the card does not say whether the 8.3B text encoder is loaded
- georgexin/cointeract (2.83B): the card names no base model or text encoder; the 2.8 GB files look like a part of a larger video model
- udgamlabs/Drishya-Tiny (0.21B): small text encoder (about 0.1B) not counted
- zheyangqin/VADER_VideoCrafter_PickScore (0.01B): adapter; its VideoCrafter base is not in the atlas

Larger models marked "own files only" in the table are larger than listed. They are over the limit or already in the larger group, so their exact total was not worked out.

Sizes corrected earlier (Ultravox, DeSTA and others) are in size_corrections.md.
