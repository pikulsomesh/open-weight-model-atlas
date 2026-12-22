# Catalog recall sweep (2026-12-09)

Leaderboard rows on v1 metrics whose model did not join a cataloged repository, looked up on the Hugging Face Hub (tools/recall_sweep.py). Generated; do not edit.

| status | rows |
|---|---:|
| found | 3595 |
| not_found | 544 |
| gated | 82 |
| in_catalog_other_task | 73 |
| pending_review | 44 |

## Edge-sized models to add (2596)

| source | source_model | hf_id | how | pipeline_tag | params_b | license | created | scores | gguf_repos | tag_accepted |
|---|---|---|---|---|---|---|---|---|---|---|
| epoch_benchmarks | Muse Spark Open | tiny-random/muse-spark-open | name_exact |  | 0.004 |  | 2026-10-25 | gpqa_diamond=0.8857 |  |  |
| epoch_benchmarks | DeepSeek V4 Flash 0731 | huggingface-mic/DeepSeek-V4-Flash-0731-mic | fuzzy_0.93 |  | 0.018 |  | 2026-10-29 | gpqa_diamond=0.9104 |  |  |
| epoch_benchmarks | Mistral 7B v0.3 | mistralai/Mistral-7B-v0.3 | name_exact_of_3 |  | 7.248 | apache-2.0 | 2024-05-22 | gpqa_diamond=0.1518 |  |  |
| epoch_benchmarks | DBRX | tiny-random/dbrx | name_exact | text-generation | 0.031 |  | 2026-11-30 | gpqa_diamond=0.3289 |  |  |
| epoch_benchmarks | Eurus-2-7B-PRIME | PRIME-RL/Eurus-2-7B-PRIME | name_exact | text-generation | 7.616 | apache-2.0 | 2024-12-31 | gpqa_diamond=0.339 | bartowski/Eurus-2-7B-PRIME-GGUF,mradermacher/Eurus-2-7B-PRIME-i1-GGUF,mradermach |  |
| lmarena | MiniMax-M1 | tiny-random/minimax-m1 | name_exact | text-generation | 0.013 |  | 2025-06-17 | lmarena_text=1343 |  |  |
| lmarena | Starling LM 7B Beta | Nexusflow/Starling-LM-7B-beta | name_exact_of_2 | text-generation | 7.242 | apache-2.0 | 2024-03-19 | lmarena_text=1132 | qwp4w3hyb/Starling-LM-7B-beta-iMat-GGUF,QuantFactory/Starling-LM-7B-beta-GGUF,mr |  |
| lmarena | Dolphin 2.2.1 Mistral 7B | dphn/dolphin-2.2.1-mistral-7b | name_exact | text-generation | 7.242 | apache-2.0 | 2023-10-30 | lmarena_text=1081 | TheBloke/dolphin-2.2.1-mistral-7B-GGUF,misfitandmisfit/dolphin-2.2.1-mistral-7B- |  |
| lmarena | StripedHyena Nous 7B | togethercomputer/StripedHyena-Nous-7B | name_exact | text-generation | 7.646 | apache-2.0 | 2023-12-04 | lmarena_text=1038 |  |  |
| lmarena | ChatGLM3 6B | zai-org/chatglm3-6b | name_exact_of_3 |  | 6.244 |  | 2023-10-25 | lmarena_text=972 |  |  |
| lmarena | MPT 7B Chat | Alchan/mpt-7b-chat | name_exact_of_3 | text-generation | 6.649 | cc-by-nc-sa-4.0 | 2024-03-29 | lmarena_text=955.2 |  |  |
| lmarena | ChatGLM2 6B | zai-org/chatglm2-6b | name_exact_of_6 |  | 6.0 |  | 2023-06-24 | lmarena_text=938.6 |  |  |
| lmarena | ChatGLM 6B | zai-org/chatglm-6b | name_exact_of_4 |  | 6.0 |  | 2023-03-13 | lmarena_text=918.5 |  |  |
| lmarena | FastChat-T5 3B | barisaydin/fastchat-t5-3b | name_exact |  | 3.0 | apache-2.0 | 2023-09-23 | lmarena_text=894.4 |  |  |
| lmarena | StableLM Tuned Alpha 7B | stabilityai/stablelm-tuned-alpha-7b | name_exact_of_3 | text-generation | 7.0 | cc-by-nc-sa-4.0 | 2023-04-19 | lmarena_text=866.6 | mradermacher/stablelm-tuned-alpha-7b-i1-GGUF,mradermacher/stablelm-tuned-alpha-7 |  |
| lmarena | HiDream-O1-Image | HiDream-ai/HiDream-O1-Image | name_exact_of_7 | image-text-to-image | 8.805 | mit | 2026-05-08 | t2i_arena=1114 |  |  |
| openvlm | InternLM-XComposer2 | stanrom/internlm-xcomposer2-7b | fuzzy_0.95 | text-generation | 7.0 | other | 2024-05-30 |  |  |  |
| openvlm | InternLM-XComposer2-4KHD | stanrom/internlm-xcomposer2-4khd-7b | fuzzy_0.96 | visual-question-answering | 7.0 | other | 2024-05-25 |  |  |  |
| openvlm | InternLM-XComposer | internlm/internlm-xcomposer-7b | fuzzy_0.94 | text-generation | 7.0 | apache-2.0 | 2023-09-26 |  |  |  |
| openvlm | LLaVA-InternLM2-7B (QLoRA) | xtuner/llava-internlm2-7b | name_exact | image-text-to-text | 7.0 |  | 2024-01-16 |  |  |  |
| openvlm | InternLM-XComposer2-1.8B | internlm/internlm-xcomposer2-vl-1_8b | fuzzy_0.96 | visual-question-answering | 8.0 | other | 2024-04-09 |  |  |  |
| openvlm | LLaVA-Next-Mistral-7B | tysirai/LLaVA-NeXT-Mistral-7B-STR | fuzzy_0.92 |  | 7.0 | apache-2.0 | 2026-12-04 |  |  |  |
| openvlm | LLaVA-Next-Vicuna-7B | mucai/llava-next-vicuna-7b-m3 | fuzzy_0.94 | text-generation | 7.063 | apache-2.0 | 2024-05-28 |  |  |  |
| openvlm | LLaVA-InternLM-7B (QLoRA) | xtuner/llava-internlm-7b | name_exact | image-text-to-text | 7.0 |  | 2023-12-11 |  |  |  |
| openvlm | ShareGPT4V-7B | Lin-Chen/ShareGPT4V-7B | name_exact_of_4 | image-text-to-text | 7.0 |  | 2023-11-20 |  |  |  |
| openvlm | VisualGLM | zai-org/visualglm-6b | fuzzy_0.90 |  | 6.0 |  | 2023-05-17 |  |  |  |
| openvlm | Mini-InternVL-Chat-2B-V1.5 | Hariprasath28/Mini-InternVL-Chat-2B-V1-5 | fuzzy_0.98 |  | 2.206 |  | 2024-11-28 |  |  |  |
| openvlm | Mini-InternVL-Chat-4B-V1.5 | OpenGVLab/Mini-InternVL-Chat-4B-V1-5 | fuzzy_0.98 | image-text-to-text | 4.147 | mit | 2024-05-28 |  |  |  |
| openvlm | LLaVA-Next-Llama3 | ChaoHuangCS/llava-next-llama3-sft | name_exact |  | 8.355 |  | 2025-11-18 |  |  |  |
| openvlm | LLaVA-Next-Interleave-7B-DPO | lmms-lab/llava-next-interleave-qwen-7b-dpo | fuzzy_0.92 | text-generation | 8.141 |  | 2024-06-26 |  |  |  |
| openvlm | LLaVA-Next-Interleave-7B | lmms-lab/llava-next-interleave-qwen-7b | fuzzy_0.91 | text-generation | 8.141 |  | 2024-06-19 |  |  |  |
| openvlm | Ola-7b | THUdyh/Ola-7b | hf_id | any-to-any | 8.879 | apache-2.0 | 2025-01-25 |  |  |  |
| openvlm | Ovis2-2B | ATH-MaaS/Ovis2-2B | hf_id | image-text-to-text | 2.456 | apache-2.0 | 2025-02-10 |  |  |  |
| openvlm | SmolVLM2-256M | HuggingFaceTB/SmolVLM2-256M-Video-Instruct | hf_id | image-text-to-text | 0.256 | apache-2.0 | 2025-02-11 |  | ggml-org/SmolVLM2-256M-Video-Instruct-GGUF,second-state/SmolVLM2-256M-Video-Inst |  |
| openvlm | SmolVLM2-500M | HuggingFaceTB/SmolVLM2-500M-Video-Instruct | hf_id | image-text-to-text | 0.507 | apache-2.0 | 2025-02-11 |  | ggml-org/SmolVLM2-500M-Video-Instruct-GGUF,second-state/SmolVLM2-500M-Video-Inst |  |
| openvlm | AKI-4B | Sony/AKI-4B-phi-3.5-mini | hf_id | image-text-to-text | 4.331 | cc-by-nc-4.0 | 2025-03-12 |  |  |  |
| openvlm | Ristretto-3B | LiAutoAD/Ristretto-3B | hf_id | image-text-to-text | 3.839 | apache-2.0 | 2025-03-26 |  |  |  |
| openvlm | SAIL-VL-1.5-2B | BytedanceDouyinContent/SAIL-VL-1d5-2B | hf_id |  | 2.471 | apache-2.0 | 2025-04-16 |  |  |  |
| openvlm | SAIL-VL-1.5-8B | BytedanceDouyinContent/SAIL-VL-1d5-8B | hf_id |  | 7.947 | apache-2.0 | 2025-04-16 |  |  |  |
| openvlm | SAIL-VL-1.6-8B | BytedanceDouyinContent/SAIL-VL-1d6-8B | hf_id |  | 8.333 | apache-2.0 | 2025-04-22 |  |  |  |
| openvlm | QTuneVL1-2B | hanchaow/QTuneVL1-2B | hf_id |  | 2.206 | mit | 2025-04-22 |  |  |  |
| openvlm | WeThink-Qwen2.5VL-7B | yangjie-cv/WeThink-Qwen2.5VL-7B | hf_id |  | 8.292 | apache-2.0 | 2025-05-21 |  |  |  |
| openvlm | valley2_dpo | bytedance-research/Valley2-DPO | hf_id |  | 8.88 | apache-2.0 | 2025-04-14 |  |  |  |
| openvlm | Flash-VL-2B-Dynamic-ISS | FlashVL/FlashVL-2B-Dynamic-ISS | hf_id | image-text-to-text | 2.533 | apache-2.0 | 2025-05-19 |  |  |  |
| openvlm | HawkVL-2B | xjtupanda/HawkVL-2B | hf_id | image-text-to-text | 2.442 | apache-2.0 | 2025-06-11 |  |  |  |
| openvlm | VARCO-VISION-2.0-1.7B | NCSOFT/VARCO-VISION-2.0-1.7B | hf_id | image-text-to-text | 2.124 | cc-by-nc-4.0 | 2025-07-08 |  |  |  |
| openvlm | QTuneVL1.5-2B | hanchaow/QTuneVL1_5-2B | hf_id | image-text-to-text | 2.089 | mit | 2025-06-23 |  |  |  |
| openvlm | QTuneVL1.5-3B | hanchaow/QTuneVL1_5-3B | hf_id | image-text-to-text | 3.755 | apache-2.0 | 2025-07-31 |  | mradermacher/QTuneVL1.5-3B-GGUF |  |
| vbench | Vivy-R-Vision-3B | vinguyen0891/Vivy-R-Vision-3B-GGUF | hf_id |  | 0.0 | apache-2.0 | 2026-10-17 |  |  |  |
| vbench | Luma | Yntec/Luma | name_exact | text-to-image | 0.86 | creativeml-openrail-m | 2023-07-24 |  |  |  |
| vbench | EasyAnimateV5.1 | alibaba-pai/EasyAnimateV5.1-7b-zh | fuzzy_0.88 |  | 6.814 | apache-2.0 | 2025-02-07 |  |  |  |
| vbench | OpenSora V1.2 (8s) | hpcai-tech/OpenSora-VAE-v1.2 | fuzzy_0.89 |  | 0.393 | apache-2.0 | 2024-06-17 |  |  |  |
| vbench | ConsistI2V | TIGER-Lab/ConsistI2V | name_exact |  | 1.25 | mit | 2024-02-25 |  |  |  |
| bigcodebench | DeepSeek-Coder-1.3B-Base | deepseek-ai/deepseek-coder-1.3b-base | hf_id | text-generation | 1.3 | other | 2023-10-28 |  | TheBloke/deepseek-coder-1.3b-base-GGUF,QuantFactory/deepseek-coder-1.3B-kexer-GG |  |
| bigcodebench | Granite-Code-8B-Instruct | ibm-granite/granite-8b-code-instruct-4k | hf_id | text-generation | 8.055 | apache-2.0 | 2024-04-26 |  | mradermacher/granite-8b-code-instruct-i1-GGUF,mradermacher/granite-8b-code-instr |  |
| bigcodebench | Granite-Code-8B-Base | ibm-granite/granite-8b-code-base-4k | hf_id | text-generation | 8.055 | apache-2.0 | 2024-04-21 |  | ibm-granite/granite-8b-code-instruct-4k-GGUF,SanctumAI/granite-8b-code-instruct- |  |
| bigcodebench | OpenCodeInterpreter-DS-6.7B | m-a-p/OpenCodeInterpreter-DS-6.7B | hf_id | text-generation | 6.741 | apache-2.0 | 2024-02-19 |  | CISCai/OpenCodeInterpreter-DS-6.7B-SOTA-GGUF,brittlewis12/OpenCodeInterpreter-DS |  |
| bigcodebench | OpenCodeInterpreter-DS-1.3B | m-a-p/OpenCodeInterpreter-DS-1.3B | hf_id | text-generation | 1.346 | apache-2.0 | 2024-02-26 |  | brittlewis12/OpenCodeInterpreter-DS-1.3B-GGUF,tensorblock/OpenCodeInterpreter-DS |  |
| bigcodebench | Codestral-Mamba | mistralai/Mamba-Codestral-7B-v0.1 | hf_id |  | 7.285 | apache-2.0 | 2024-07-16 |  |  |  |
| bigcodebench | Mistral-7B-v0.3 | mistralai/Mistral-7B-v0.3 | hf_id |  | 7.248 | apache-2.0 | 2024-05-22 |  |  |  |
| bigcodebench | WaveCoder-Ultra-6.7B | microsoft/wavecoder-ultra-6.7b | hf_id | text-generation | 6.7 | mit | 2024-04-11 |  | mradermacher/wavecoder-ultra-6.7b-i1-GGUF,tensorblock/wavecoder-ultra-6.7b-GGUF, |  |
| bigcodebench | AutoCoder-S-6.7B | Bin12345/AutoCoder_S_6.7B | hf_id | text-generation | 6.741 | apache-2.0 | 2024-05-23 |  | legraphista/AutoCoder_S_6.7B-IMat-GGUF,QuantFactory/AutoCoder_S_6.7B-GGUF,tburge |  |
| bigcodebench | AutoCoder-QW-7B | Bin12345/AutoCoder_QW_7B | hf_id | text-generation | 7.25 | apache-2.0 | 2024-06-23 |  |  |  |
| bigcodebench | ReflectionCoder-DS-6.7B | SenseLLM/ReflectionCoder-DS-6.7B | hf_id | text-generation | 6.739 | apache-2.0 | 2024-05-28 |  | mradermacher/ReflectionCoder-DS-6.7B-i1-GGUF,mradermacher/ReflectionCoder-DS-6.7 |  |
| bigcodebench | ReflectionCoder-CL-7B | SenseLLM/ReflectionCoder-CL-7B | hf_id | text-generation | 6.739 | apache-2.0 | 2024-05-28 |  | mradermacher/ReflectionCoder-CL-7B-GGUF,mradermacher/ReflectionCoder-CL-7B-i1-GG |  |
| bigcodebench | Artigenz-Coder-DS-6.7B | Artigenz/Artigenz-Coder-DS-6.7B | hf_id | text-generation | 6.741 | other | 2024-04-15 |  | tensorblock/Artigenz-Coder-DS-6.7B-GGUF,lucid-gunner/Artigenz-Coder-DS-6.7B-Q8_0 |  |
| bigcodebench | Nxcode-CQ-7B-Orpo | NTQAI/Nxcode-CQ-7B-orpo | hf_id | text-generation | 7.25 | other | 2024-04-24 |  | legraphista/Nxcode-CQ-7B-orpo-IMat-GGUF,CISCai/Nxcode-CQ-7B-orpo-SOTA-GGUF,Quant |  |
| bigcodebench | OpenCoder-8B-Instruct | infly/OpenCoder-8B-Instruct | hf_id | text-generation | 7.771 | other | 2024-11-07 |  | bartowski/OpenCoder-8B-Instruct-GGUF,mradermacher/OpenCoder-8B-Instruct-i1-GGUF, |  |
| longbench_v2 | NExtLong 8B (2025-01-23) | caskcsg/Llama-3-8B-NExtLong-512K-Instruct | hf_id |  | 8.03 |  | 2025-01-21 |  |  |  |
| mmau | Audio Reasoner (8.2B) | zhifeixie/Audio-Reasoner | name_exact |  | 8.397 | mit | 2025-03-05 |  |  |  |
| open_llm_leaderboard_v2 | haoranxu/Llama-3-Instruct-8B-SimPO | haoranxu/Llama-3-Instruct-8B-SimPO | hf_id | text-generation | 8.03 | llama3 | 2024-06-07 |  |  |  |
| open_llm_leaderboard_v2 | hon9kon9ize/CantoneseLLMChat-v0.5 | hon9kon9ize/CantoneseLLMChat-v0.5 | hf_id | text-generation | 6.069 | apache-2.0 | 2024-07-01 |  | mradermacher/CantoneseLLMChat-v0.5-GGUF |  |
| open_llm_leaderboard_v2 | hon9kon9ize/CantoneseLLMChat-v1.0-7B | hon9kon9ize/CantoneseLLMChat-v1.0-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-02 |  | mradermacher/CantoneseLLMChat-v1.0-7B-GGUF,tensorblock/CantoneseLLMChat-v1.0-7B- |  |
| open_llm_leaderboard_v2 | haoranxu/Llama-3-Instruct-8B-CPO-SimPO | haoranxu/Llama-3-Instruct-8B-CPO-SimPO | hf_id | text-generation | 8.03 | mit | 2024-06-19 |  | tensorblock/Llama-3-Instruct-8B-CPO-SimPO-GGUF |  |
| open_llm_leaderboard_v2 | grimjim/llama-3-Nephilim-v3-8B | grimjim/llama-3-Nephilim-v3-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-14 |  | bartowski/llama-3-Nephilim-v3-8B-GGUF,mradermacher/llama-3-Nephilim-v3-8B-i1-GGU |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v3-Gemma2-8k-9B | grimjim/Magnolia-v3-Gemma2-8k-9B | hf_id | text-generation | 9.242 | gemma | 2024-12-30 |  | mradermacher/Magnolia-v3-Gemma2-8k-9B-GGUF,mradermacher/Magnolia-v3-Gemma2-8k-9B |  |
| open_llm_leaderboard_v2 | grimjim/Magot-v1-Gemma2-8k-9B | grimjim/Magot-v1-Gemma2-8k-9B | hf_id | text-generation | 9.242 | gemma | 2024-09-09 |  | mradermacher/Magot-v1-Gemma2-8k-9B-i1-GGUF,mradermacher/Magot-v1-Gemma2-8k-9B-GG |  |
| open_llm_leaderboard_v2 | grimjim/Magot-v2-Gemma2-8k-9B | grimjim/Magot-v2-Gemma2-8k-9B | hf_id | text-generation | 9.242 | gemma | 2024-09-27 |  | mradermacher/Magot-v2-Gemma2-8k-9B-GGUF,mradermacher/Magot-v2-Gemma2-8k-9B-i1-GG |  |
| open_llm_leaderboard_v2 | grimjim/SauerHuatuoSkywork-o1-Llama-3.1-8B | grimjim/SauerHuatuoSkywork-o1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-27 |  | grimjim/SauerHuatuoSkywork-o1-Llama-3.1-8B-GGUF |  |
| open_llm_leaderboard_v2 | grimjim/llama-3-Nephilim-v1-8B | grimjim/llama-3-Nephilim-v1-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-21 |  | grimjim/llama-3-Nephilim-v1-8B-GGUF,Ransss/llama-3-Nephilim-v1-8B-Q8_0-GGUF,feat |  |
| open_llm_leaderboard_v2 | grimjim/llama-3-Nephilim-v2-8B | grimjim/llama-3-Nephilim-v2-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-26 |  | mradermacher/llama-3-Nephilim-v2-8B-i1-GGUF,mradermacher/llama-3-Nephilim-v2-8B- |  |
| open_llm_leaderboard_v2 | grimjim/llama-3-Nephilim-v2.1-8B | grimjim/llama-3-Nephilim-v2.1-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-09 |  | mradermacher/llama-3-Nephilim-v2.1-8B-i1-GGUF,mradermacher/llama-3-Nephilim-v2.1 |  |
| open_llm_leaderboard_v2 | gupta-tanish/llama-7b-dpo-baseline | gupta-tanish/llama-7b-dpo-baseline | hf_id | text-generation | 6.738 | apache-2.0 | 2024-09-29 |  |  |  |
| open_llm_leaderboard_v2 | gz987/qwen2.5-7b-cabs-v0.1 | gz987/qwen2.5-7b-cabs-v0.1 | hf_id |  | 7.616 | mit | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | gz987/qwen2.5-7b-cabs-v0.2 | gz987/qwen2.5-7b-cabs-v0.2 | hf_id |  | 7.616 | mit | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | gz987/qwen2.5-7b-cabs-v0.3 | gz987/qwen2.5-7b-cabs-v0.3 | hf_id |  | 7.616 | mit | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | gz987/qwen2.5-7b-cabs-v0.4 | gz987/qwen2.5-7b-cabs-v0.4 | hf_id |  | 7.616 | mit | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | iRyanBell/ARC1-II | iRyanBell/llama3.0-ARC1-II-8b | hf_id | text-generation | 8.03 | llama3 | 2024-06-12 |  |  |  |
| open_llm_leaderboard_v2 | iRyanBell/ARC1 | iRyanBell/llama3.0-ARC1-8b | hf_id | text-generation | 8.03 | llama3 | 2024-05-30 |  |  |  |
| open_llm_leaderboard_v2 | flammenai/flammen15-gutenberg-DPO-v1-7B | flammenai/flammen15-gutenberg-DPO-v1-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-05 |  | mradermacher/flammen15-gutenberg-DPO-v1-7B-GGUF |  |
| open_llm_leaderboard_v2 | fblgit/miniclaus-qw1.5B-UNAMGS | fblgit/miniclaus-qw1.5B-UNAMGS | hf_id | text-generation | 1.777 | other | 2024-11-01 |  | bartowski/miniclaus-qw1.5B-UNAMGS-GGUF,mradermacher/miniclaus-qw1.5B-UNAMGS-i1-G |  |
| open_llm_leaderboard_v2 | fblgit/miniclaus-qw1.5B-UNAMGS-GRPO | fblgit/miniclaus-qw1.5B-UNAMGS-GRPO | hf_id | text-generation | 1.544 | other | 2025-02-03 |  | bartowski/fblgit_miniclaus-qw1.5B-UNAMGS-GRPO-GGUF,mradermacher/miniclaus-qw1.5B |  |
| open_llm_leaderboard_v2 | fblgit/pancho-v1-qw25-3B-UNAMGS | fblgit/pancho-v1-qw25-3B-UNAMGS | hf_id |  | 3.397 | other | 2024-11-04 |  |  |  |
| open_llm_leaderboard_v2 | fblgit/una-cybertron-7b-v2-bf16 | fblgit/una-cybertron-7b-v2-bf16 | hf_id | text-generation | 7.242 | apache-2.0 | 2023-12-02 |  | TheBloke/una-cybertron-7B-v2-GGUF,featherless-ai-quants/fblgit-una-cybertron-7b- |  |
| open_llm_leaderboard_v2 | flammenai/Mahou-1.2a-llama3-8B | flammenai/Mahou-1.2a-llama3-8B | hf_id | text-generation | 8.03 | llama3 | 2024-05-25 |  | mradermacher/Mahou-1.2a-llama3-8B-i1-GGUF,mradermacher/Mahou-1.2a-llama3-8B-GGUF |  |
| open_llm_leaderboard_v2 | flammenai/Mahou-1.2a-mistral-7B | flammenai/Mahou-1.2a-mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-18 |  | mradermacher/Mahou-1.2a-mistral-7B-i1-GGUF,mradermacher/Mahou-1.2a-mistral-7B-GG |  |
| open_llm_leaderboard_v2 | fblgit/juanako-7b-UNA | fblgit/juanako-7b-UNA | hf_id | text-generation | 7.242 | apache-2.0 | 2023-11-27 |  | TheBloke/juanako-7B-UNA-GGUF,mradermacher/juanako-7b-UNA-i1-GGUF,mradermacher/ju |  |
| open_llm_leaderboard_v2 | fluently-lm/Llama-TI-8B | fluently-lm/Llama-TI-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-07 |  | mradermacher/Llama-TI-8B-i1-GGUF,mradermacher/Llama-TI-8B-GGUF |  |
| open_llm_leaderboard_v2 | fluently-lm/Llama-TI-8B-Instruct | fluently-lm/Llama-TI-8B-Instruct | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-07 |  | mradermacher/Llama-TI-8B-Instruct-i1-GGUF,mradermacher/Llama-TI-8B-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | gmonsoon/SahabatAI-MediChatIndo-8B-v1 | gmonsoon/SahabatAI-MediChatIndo-8B-v1 | hf_id |  | 8.03 | llama3 | 2024-11-19 |  |  |  |
| open_llm_leaderboard_v2 | euclaise/ReMask-3B | euclaise/ReMask-3B | hf_id | text-generation | 2.795 | cc-by-sa-4.0 | 2024-03-28 |  | mradermacher/ReMask-3B-GGUF |  |
| open_llm_leaderboard_v2 | failspy/Llama-3-8B-Instruct-MopeyMule | failspy/Llama-3-8B-Instruct-MopeyMule | hf_id | text-generation | 8.03 | other | 2024-05-30 |  | legraphista/Llama-3-8B-Instruct-MopeyMule-IMat-GGUF,mradermacher/Llama-3-8B-Inst |  |
| open_llm_leaderboard_v2 | failspy/Llama-3-8B-Instruct-abliterated | failspy/Llama-3-8B-Instruct-abliterated | hf_id | text-generation | 8.03 | llama3 | 2024-05-07 |  | mradermacher/Llama-3-8B-Instruct-abliterated-GGUF,mradermacher/Llama-3-8B-Instru |  |
| open_llm_leaderboard_v2 | gmonsoon/gemma2-9b-sahabatai-v1-instruct-BaseTIES | gmonsoon/SahabatAI-Lion-9B-TIES-v1 | hf_id |  | 9.242 | gemma | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | fblgit/UNA-TheBeagle-7b-v1 | fblgit/UNA-TheBeagle-7b-v1 | hf_id | text-generation | 7.242 | cc-by-nc-nd-4.0 | 2024-01-09 |  | TheBloke/UNA-TheBeagle-7B-v1-GGUF,mradermacher/UNA-TheBeagle-7b-v1-i1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | fblgit/cybertron-v4-qw7B-MGS | fblgit/cybertron-v4-qw7B-MGS | hf_id | text-generation | 7.616 | other | 2024-10-29 |  | bartowski/cybertron-v4-qw7B-MGS-GGUF,MaziyarPanahi/cybertron-v4-qw7B-MGS-GGUF,mr |  |
| open_llm_leaderboard_v2 | fblgit/cybertron-v4-qw7B-UNAMGS | fblgit/cybertron-v4-qw7B-UNAMGS | hf_id | text-generation | 7.616 | other | 2024-11-18 |  | bartowski/cybertron-v4-qw7B-UNAMGS-GGUF,mradermacher/cybertron-v4-qw7B-UNAMGS-i1 |  |
| open_llm_leaderboard_v2 | grimjim/Llama-3-Instruct-8B-SPPO-Iter3-SimPO-merge | grimjim/Llama-3-Instruct-8B-SPPO-Iter3-SimPO-merge | hf_id | text-generation | 8.03 | llama3 | 2024-06-28 |  | mradermacher/Llama-3-Instruct-8B-SPPO-Iter3-SimPO-merge-i1-GGUF,mradermacher/Lla |  |
| open_llm_leaderboard_v2 | grimjim/DeepSauerHuatuoSkywork-R1-o1-Llama-3.1-8B | grimjim/DeepSauerHuatuoSkywork-R1-o1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-30 |  | mradermacher/DeepSauerHuatuoSkywork-R1-o1-Llama-3.1-8B-i1-GGUF,mradermacher/Deep |  |
| open_llm_leaderboard_v2 | grimjim/Gigantes-v1-gemma2-9b-it | grimjim/Gigantes-v1-gemma2-9b-it | hf_id | text-generation | 9.242 | gemma | 2024-12-28 |  | mradermacher/Gigantes-v1-gemma2-9b-it-i1-GGUF,mradermacher/Gigantes-v1-gemma2-9b |  |
| open_llm_leaderboard_v2 | grimjim/Gigantes-v2-gemma2-9b-it | grimjim/Gigantes-v2-gemma2-9b-it | hf_id | text-generation | 9.242 | gemma | 2024-12-29 |  | mradermacher/Gigantes-v2-gemma2-9b-it-GGUF |  |
| open_llm_leaderboard_v2 | grimjim/Gigantes-v3-gemma2-9b-it | grimjim/Gigantes-v3-gemma2-9b-it | hf_id | text-generation | 9.242 | gemma | 2024-12-29 |  | mradermacher/Gigantes-v3-gemma2-9b-it-GGUF |  |
| open_llm_leaderboard_v2 | grimjim/HuatuoSkywork-o1-Llama-3.1-8B | grimjim/HuatuoSkywork-o1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-02 |  | mradermacher/HuatuoSkywork-o1-Llama-3.1-8B-GGUF,mradermacher/HuatuoSkywork-o1-Ll |  |
| open_llm_leaderboard_v2 | grimjim/Llama-3-Instruct-8B-SimPO-SPPO-Iter3-merge | grimjim/Llama-3-Instruct-8B-SimPO-SPPO-Iter3-merge | hf_id | text-generation | 8.03 | llama3 | 2024-06-28 |  | mradermacher/Llama-3-Instruct-8B-SimPO-SPPO-Iter3-merge-i1-GGUF,mradermacher/Lla |  |
| open_llm_leaderboard_v2 | grimjim/Llama-3.1-8B-Instruct-abliterated_via_adapter | grimjim/Llama-3.1-8B-Instruct-abliterated_via_adapter | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-25 |  | grimjim/Llama-3.1-8B-Instruct-abliterated_via_adapter-GGUF,featherless-ai-quants |  |
| open_llm_leaderboard_v2 | grimjim/Llama-3.1-Bonsaikraft-8B-Instruct | grimjim/Llama-3.1-Bonsaikraft-8B-Instruct | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-30 |  | mradermacher/Llama-3.1-Bonsaikraft-8B-Instruct-i1-GGUF,mradermacher/Llama-3.1-Bo |  |
| open_llm_leaderboard_v2 | grimjim/Llama-Nephilim-Metamorphosis-v2-8B | grimjim/Llama-Nephilim-Metamorphosis-v2-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-14 |  | mradermacher/Llama-Nephilim-Metamorphosis-v2-8B-i1-GGUF,mradermacher/Llama-Nephi |  |
| open_llm_leaderboard_v2 | grimjim/Llama3.1-SuperNovaLite-HuatuoSkywork-o1-8B | grimjim/Llama3.1-SuperNovaLite-HuatuoSkywork-o1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-07 |  | mradermacher/Llama3.1-SuperNovaLite-HuatuoSkywork-o1-8B-GGUF,mradermacher/Llama3 |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v1-Gemma2-8k-9B | grimjim/Magnolia-v1-Gemma2-8k-9B | hf_id | text-generation | 9.242 | gemma | 2024-10-08 |  | mradermacher/Magnolia-v1-Gemma2-8k-9B-GGUF,mradermacher/Magnolia-v1-Gemma2-8k-9B |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v2-Gemma2-8k-9B | grimjim/Magnolia-v2-Gemma2-8k-9B | hf_id | text-generation | 9.242 | gemma | 2024-10-09 |  | mradermacher/Magnolia-v2-Gemma2-8k-9B-GGUF,mradermacher/Magnolia-v2-Gemma2-8k-9B |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.15-02.10-RP | icefog72/IceWhiskeyRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-10-02 |  | mradermacher/IceWhiskeyRP-7b-i1-GGUF,mradermacher/Ice0.15-02.10-RP-GGUF,MaziyarP |  |
| open_llm_leaderboard_v2 | langgptai/qwen1.5-7b-chat-sa-v0.1 | langgptai/qwen1.5-7b-chat-sa-v0.1 | hf_id |  | 7.0 | other | 2024-05-30 |  |  |  |
| open_llm_leaderboard_v2 | laislemke/LLaMA-2-vicuna-7b-slerp | laislemke/LLaMA-2-vicuna-7b-slerp | hf_id | text-generation | 6.738 | llama2 | 2024-07-03 |  |  |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-0.5B-FT-V5-MUSR | lalainy/ECE-PRYMMAL-0.5B-FT-V5-MUSR | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-22 |  | mradermacher/ECE-PRYMMAL-0.5B-FT-V5-MUSR-GGUF |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-0.5B-SLERP-V4 | lalainy/ECE-PRYMMAL-0.5B-SLERP-V4 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-22 |  |  |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-YL-0.5B-SLERP-BIS-V1 | lalainy/ECE-PRYMMAL-YL-0.5B-SLERP-BIS-V1 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-11-09 |  | mradermacher/ECE-PRYMMAL-YL-0.5B-SLERP-BIS-V1-GGUF |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-YL-1B-SLERP-V3 | lalainy/ECE-PRYMMAL-YL-1B-SLERP-V3 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-12 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V3-GGUF |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-YL-1B-SLERP-V4 | lalainy/ECE-PRYMMAL-YL-1B-SLERP-V4 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-12 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V4-GGUF |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-YL-6B-SLERP-V1 | lalainy/ECE-PRYMMAL-YL-6B-SLERP-V1 | hf_id | text-generation | 6.061 | apache-2.0 | 2024-11-08 |  | mradermacher/ECE-PRYMMAL-YL-6B-SLERP-V1-GGUF |  |
| open_llm_leaderboard_v2 | lalainy/ECE-PRYMMAL-YL-6B-SLERP-V2 | lalainy/ECE-PRYMMAL-YL-6B-SLERP-V2 | hf_id | text-generation | 6.061 | apache-2.0 | 2024-11-09 |  | mradermacher/ECE-PRYMMAL-YL-6B-SLERP-V2-GGUF |  |
| open_llm_leaderboard_v2 | kz919/QwQ-0.5B-Distilled-SFT | kz919/QwQ-0.5B-Distilled-SFT | hf_id | text-generation | 0.494 | apache-2.0 | 2025-01-05 |  | mradermacher/QwQ-0.5B-Distilled-SFT-GGUF,Cran-May/QwQ-0.5B-Distilled-SFT-Q5_K_M- |  |
| open_llm_leaderboard_v2 | lemon07r/Llama-3-RedMagic4-8B | lemon07r/Llama-3-RedMagic4-8B | hf_id | text-generation | 8.03 | llama3 | 2024-06-19 |  | mradermacher/Llama-3-RedMagic4-8B-GGUF,featherless-ai-quants/lemon07r-Llama-3-Re |  |
| open_llm_leaderboard_v2 | lemon07r/llama-3-NeuralMahou-8b | lemon07r/llama-3-NeuralMahou-8b | hf_id | text-generation | 8.03 | llama3 | 2024-05-30 |  | mradermacher/llama-3-NeuralMahou-8b-GGUF |  |
| open_llm_leaderboard_v2 | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-full | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-full | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-04-25 |  | tensorblock/suzume-llama-3-8B-multilingual-orpo-borda-full-GGUF,featherless-ai-q |  |
| open_llm_leaderboard_v2 | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-top25 | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-top25 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-04-26 |  | tensorblock/suzume-llama-3-8B-multilingual-orpo-borda-top25-GGUF,featherless-ai- |  |
| open_llm_leaderboard_v2 | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-top75 | lightblue/suzume-llama-3-8B-multilingual-orpo-borda-top75 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-04-26 |  | tensorblock/suzume-llama-3-8B-multilingual-orpo-borda-top75-GGUF,featherless-ai- |  |
| open_llm_leaderboard_v2 | kaist-ai/janus-7b | kaist-ai/janus-7b | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-04 |  | tensorblock/janus-7b-GGUF |  |
| open_llm_leaderboard_v2 | kaist-ai/janus-dpo-7b | kaist-ai/janus-dpo-7b | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-25 |  | mradermacher/janus-dpo-7b-i1-GGUF,mradermacher/janus-dpo-7b-GGUF |  |
| open_llm_leaderboard_v2 | kaist-ai/janus-rm-7b | kaist-ai/janus-rm-7b | hf_id |  | 7.111 | apache-2.0 | 2024-05-09 |  |  |  |
| open_llm_leaderboard_v2 | kevin009/llamaRAGdrama | kevin009/llamaRAGdrama | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-04 |  | mradermacher/llamaRAGdrama-GGUF,mradermacher/llamaRAGdrama-i1-GGUF,tensorblock/l |  |
| open_llm_leaderboard_v2 | khulaifi95/Llama-3.1-8B-Reason-Blend-888k | khulaifi95/Llama-3.1-8B-Reason-Blend-888k | hf_id | text-generation | 8.03 | other | 2024-12-24 |  | mradermacher/Llama-3.1-8B-Reason-Blend-888k-i1-GGUF,mradermacher/Llama-3.1-8B-Re |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-1B-chat | meditsolutions/Llama-3.2-SUN-1B-chat | hf_id | text-generation | 1.498 | llama3.2 | 2024-11-03 |  | mradermacher/Llama-3.2-SUN-1B-chat-i1-GGUF,mradermacher/Llama-3.2-SUN-1B-chat-GG |  |
| open_llm_leaderboard_v2 | maldv/badger-kappa-llama-3-8b | maldv/badger-kappa-llama-3-8b | hf_id | text-generation | 8.03 | llama3 | 2024-06-02 |  | mradermacher/badger-kappa-llama-3-8b-i1-GGUF,mradermacher/badger-kappa-llama-3-8 |  |
| open_llm_leaderboard_v2 | maldv/badger-lambda-llama-3-8b | maldv/badger-lambda-llama-3-8b | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-10 |  | mradermacher/badger-lambda-llama-3-8b-i1-GGUF,QuantFactory/badger-lambda-llama-3 |  |
| open_llm_leaderboard_v2 | maldv/badger-mu-llama-3-8b | maldv/badger-mu-llama-3-8b | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-27 |  | mradermacher/badger-mu-llama-3-8b-i1-GGUF,MaziyarPanahi/badger-mu-llama-3-8b-GGU |  |
| open_llm_leaderboard_v2 | maldv/badger-writer-llama-3-8b | maldv/badger-writer-llama-3-8b | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-17 |  | mradermacher/badger-writer-llama-3-8b-GGUF,mradermacher/badger-writer-llama-3-8b |  |
| open_llm_leaderboard_v2 | marcuscedricridia/Cheng-1 | haveanidia/Cheng-1 | hf_id | text-generation | 7.613 | mit | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | maywell/Qwen2-7B-Multilingual-RP | maywell/Qwen2-7B-Multilingual-RP | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-24 |  | mradermacher/Qwen2-7B-Multilingual-RP-GGUF,mradermacher/Qwen2-7B-Multilingual-RP |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.1-MedIT-SUN-8B | meditsolutions/Llama-3.1-MedIT-SUN-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-06 |  | mradermacher/Llama-3.1-MedIT-SUN-8B-i1-GGUF,mradermacher/Llama-3.1-MedIT-SUN-8B- |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-1B-Instruct | meditsolutions/Llama-3.2-SUN-1B-Instruct | hf_id | text-generation | 1.498 | llama3.2 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-2.4B-checkpoint-26000 | meditsolutions/Llama-3.2-SUN-2.5B-chat | hf_id | text-generation | 2.472 | llama3.2 | 2024-09-27 |  | mradermacher/Llama-3.2-SUN-2.5B-chat-i1-GGUF,mradermacher/Llama-3.2-SUN-2.5B-cha |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-2.4B-checkpoint-34800 | meditsolutions/Llama-3.2-SUN-2.5B-chat | hf_id | text-generation | 2.472 | llama3.2 | 2024-09-27 |  | mradermacher/Llama-3.2-SUN-2.5B-chat-i1-GGUF,mradermacher/Llama-3.2-SUN-2.5B-cha |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-2.4B-v1.0.0 | meditsolutions/Llama-3.2-SUN-2.5B-chat | hf_id | text-generation | 2.472 | llama3.2 | 2024-09-27 |  | mradermacher/Llama-3.2-SUN-2.5B-chat-i1-GGUF,mradermacher/Llama-3.2-SUN-2.5B-cha |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-2.5B-chat | meditsolutions/Llama-3.2-SUN-2.5B-chat | hf_id | text-generation | 2.472 | llama3.2 | 2024-09-27 |  | mradermacher/Llama-3.2-SUN-2.5B-chat-i1-GGUF,mradermacher/Llama-3.2-SUN-2.5B-cha |  |
| open_llm_leaderboard_v2 | meditsolutions/Llama-3.2-SUN-HDIC-1B-Instruct | meditsolutions/Llama-3.2-SUN-HDIC-1B-Instruct | hf_id | text-generation | 1.498 | llama3.2 | 2024-12-11 |  | mradermacher/Llama-3.2-SUN-HDIC-1B-Instruct-i1-GGUF,mradermacher/Llama-3.2-SUN-H |  |
| open_llm_leaderboard_v2 | meditsolutions/MSH-Lite-7B-v1-Bielik-v2.3-Instruct-Llama-Prune | meditsolutions/MSH-Lite-7B-v1-Bielik-v2.3-Instruct-Llama-Prune | hf_id | text-generation | 7.646 | apache-2.0 | 2024-11-12 |  | mradermacher/MSH-Lite-7B-v1-Bielik-v2.3-Instruct-Llama-Prune-GGUF,mradermacher/M |  |
| open_llm_leaderboard_v2 | meditsolutions/MedIT-Mesh-3B-Instruct | meditsolutions/MedIT-Mesh-3B-Instruct | hf_id |  | 3.821 | mit | 2024-11-01 |  |  |  |
| open_llm_leaderboard_v2 | lordjia/Qwen2-Cantonese-7B-Instruct | lordjia/Qwen2-Cantonese-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2024-07-13 |  | mradermacher/Qwen2-Cantonese-7B-Instruct-GGUF,featherless-ai-quants/lordjia-Qwen |  |
| open_llm_leaderboard_v2 | llmat/Mistral-v0.3-7B-ORPO | llmat/Mistral-v0.3-7B-ORPO | hf_id | text-generation | 7.248 | apache-2.0 | 2024-08-04 |  | bartowski/Mistral-v0.3-7B-ORPO-GGUF,mradermacher/Mistral-v0.3-7B-ORPO-GGUF |  |
| open_llm_leaderboard_v2 | llnYou/ECE-PRYMMAL-YL-1B-SLERP-V5 | llnYou/ECE-PRYMMAL-YL-1B-SLERP-V5 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-12 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V5-GGUF |  |
| open_llm_leaderboard_v2 | llnYou/ECE-PRYMMAL-YL-1B-SLERP-V6 | llnYou/ECE-PRYMMAL-YL-1B-SLERP-V6 | hf_id | text-generation | 1.357 | apache-2.0 | 2024-11-13 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V6-GGUF |  |
| open_llm_leaderboard_v2 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V1 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V1 | hf_id | text-generation | 2.81 | apache-2.0 | 2024-11-12 |  | mradermacher/ECE-PRYMMAL-YL-3B-SLERP-V1-GGUF |  |
| open_llm_leaderboard_v2 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V2 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V2 | hf_id | text-generation | 2.81 | apache-2.0 | 2024-11-12 |  | mradermacher/ECE-PRYMMAL-YL-3B-SLERP-V2-GGUF |  |
| open_llm_leaderboard_v2 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V3 | llnYou/ECE-PRYMMAL-YL-3B-SLERP-V3 | hf_id | text-generation | 3.821 | apache-2.0 | 2024-11-13 |  | mradermacher/ECE-PRYMMAL-YL-3B-SLERP-V3-GGUF |  |
| open_llm_leaderboard_v2 | lodrick-the-lafted/llama-3.1-8b-instruct-ortho-v7 | lodrick-the-lafted/llama-3.1-8b-instruct-ortho-v7 | hf_id | text-generation | 8.03 | wtfpl | 2024-07-25 |  | mradermacher/llama-3.1-8b-instruct-ortho-v7-i1-GGUF,mradermacher/llama-3.1-8b-in |  |
| open_llm_leaderboard_v2 | lordjia/Llama-3-Cantonese-8B-Instruct | lordjia/Llama-3-Cantonese-8B-Instruct | hf_id | text-generation | 8.03 | llama3 | 2024-07-16 |  | mradermacher/Llama-3-Cantonese-8B-Instruct-GGUF,featherless-ai-quants/lordjia-Ll |  |
| open_llm_leaderboard_v2 | lt-asset/nova-1.3b | lt-asset/nova-1.3b | hf_id | text-generation | 1.347 | bsd-3-clause-clear | 2024-01-20 |  |  |  |
| open_llm_leaderboard_v2 | lunahr/thea-3b-50r-u1 | lunahr/thea-3b-50r-u1 | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-11 |  | mradermacher/thea-3b-50r-u1-GGUF |  |
| open_llm_leaderboard_v2 | macadeliccc/magistrate-3.2-3b-base | macadeliccc/magistrate-3.2-3b-base | hf_id | text-generation | 3.213 | llama3.2 | 2024-09-28 |  | macadeliccc/magistrate-3.2-3b-it-GGUF,mradermacher/magistrate-3.2-3b-base-GGUF |  |
| open_llm_leaderboard_v2 | macadeliccc/magistrate-3.2-3b-it | macadeliccc/magistrate-3.2-3b-it | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-01 |  | mradermacher/magistrate-3.2-3b-it-GGUF |  |
| open_llm_leaderboard_v2 | magnifi/Phi3_intent_v56_3_w_unknown_5_lr_0.002 | magnifi/Phi3_intent_v56_3_w_unknown_5_lr_0.002 | hf_id | text-generation | 3.821 | apache-2.0 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | invisietch/EtherealRainbow-v0.3-8B | invisietch/EtherealRainbow-v0.3-8B | hf_id | text-generation | 8.03 | llama3 | 2024-06-19 |  | mradermacher/EtherealRainbow-v0.3-8B-GGUF,mradermacher/EtherealRainbow-v0.3-8B-i |  |
| open_llm_leaderboard_v2 | icefog72/IceNalyvkaRP-7b | icefog72/IceNalyvkaRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2025-01-26 |  | mradermacher/IceNalyvkaRP-7b-GGUF,mradermacher/Ice0.70-25.01-RP-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | ifable/gemma-2-Ifable-9B | ifable/gemma-2-Ifable-9B | hf_id | text-generation | 9.242 | gemma | 2024-09-10 |  | Hampetiudo/gemma-2-Ifable-9B-i1-GGUF,mradermacher/gemma-2-Ifable-9B-GGUF,DevQuas |  |
| open_llm_leaderboard_v2 | ilsp/Llama-Krikri-8B-Instruct | ilsp/Llama-Krikri-8B-Instruct | hf_id | text-generation | 8.202 | llama3.1 | 2025-02-07 |  | ilsp/Llama-Krikri-8B-Instruct-GGUF,bartowski/ilsp_Llama-Krikri-8B-Instruct-GGUF, |  |
| open_llm_leaderboard_v2 | invisietch/EtherealRainbow-v0.2-8B | invisietch/EtherealRainbow-v0.2-8B | hf_id | text-generation | 8.03 | llama3 | 2024-06-12 |  | mradermacher/EtherealRainbow-v0.2-8B-GGUF,mradermacher/EtherealRainbow-v0.2-8B-i |  |
| open_llm_leaderboard_v2 | icefog72/IceMartiniRP-7b | icefog72/IceMartiniV1RP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-09-24 |  | mradermacher/IceMartiniV1RP-7b-GGUF,MaziyarPanahi/IceMartiniV1RP-7b-GGUF,mraderm |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen-7B-nerd-uncensored-v1.0 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-30 |  | featherless-ai-quants/jeffmeloy-Qwen2.5-7B-nerd-uncensored-v1.0-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-minperplexity-2 | jeffmeloy/Qwen2.5-7B-minperplexity-2 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-03 |  | sizzlebop/Qwen2.5-7B-minperplexity-2-Q4_K_M-GGUF,sizzlebop/Qwen2.5-7B-minperplex |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v0.9 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v0.9 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-02 |  | mradermacher/Qwen2.5-7B-nerd-uncensored-v0.9-i1-GGUF,mradermacher/Qwen2.5-7B-ner |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.68-25.01-RP | icefog72/Ice0.68-25.01-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2025-01-25 |  | mradermacher/Ice0.68-25.01-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.16-02.10-RP | icefog72/Ice0.16-02.10-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-10-02 |  | mradermacher/Ice0.16-02.10-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.17-03.10-RP | icefog72/Ice0.17-03.10-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-10-03 |  | mradermacher/Ice0.17-03.10-RP-GGUF,mradermacher/Ice0.17-03.10-RP-i1-GGUF,Ransss/ |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.31-08.11-RP | icefog72/Ice0.31-08.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-08 |  | mradermacher/Ice0.31-08.11-RP-GGUF,mradermacher/Ice0.31-08.11-RP-i1-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.32-10.11-RP | icefog72/Ice0.32-10.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-11 |  | mradermacher/Ice0.32-10.11-RP-i1-GGUF,mradermacher/Ice0.32-10.11-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.34b-14.11-RP | icefog72/Ice0.34b-14.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-14 |  | mradermacher/Ice0.34b-14.11-RP-i1-GGUF,mradermacher/Ice0.34b-14.11-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.37-18.11-RP | icefog72/Ice0.37-18.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-18 |  | mradermacher/Ice0.37-18.11-RP-i1-GGUF,mradermacher/Ice0.37-18.11-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.40-20.11-RP | icefog72/IceDrunkenCherryRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-21 |  | bartowski/IceDrunkenCherryRP-7b-GGUF,mradermacher/Ice0.40-20.11-RP-i1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.41-22.11-RP | icefog72/Ice0.41-22.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-22 |  | mradermacher/Ice0.41-22.11-RP-i1-GGUF,mradermacher/Ice0.41-22.11-RP-GGUF |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-30 |  | featherless-ai-quants/jeffmeloy-Qwen2.5-7B-nerd-uncensored-v1.0-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.69-25.01-RP | icefog72/Ice0.69-25.01-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2025-01-26 |  | mradermacher/Ice0.69-25.01-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.70-25.01-RP | icefog72/IceNalyvkaRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2025-01-26 |  | mradermacher/IceNalyvkaRP-7b-GGUF,mradermacher/Ice0.70-25.01-RP-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.77-02.02-RP | icefog72/Ice0.77-02.02-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2025-02-02 |  | mradermacher/Ice0.77-02.02-RP-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/IceDrinkByFrankensteinV3RP | icefog72/IceDrinkByFrankensteinV3RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | icefog72/IceDrinkNameGoesHereRP-7b-Model_Stock | icefog72/IceDrinkNameGoesHereV0RP-7b-Model_Stock | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-09-14 |  | mradermacher/IceDrinkNameGoesHereV0RP-7b-Model_Stock-GGUF,mradermacher/IceDrinkN |  |
| open_llm_leaderboard_v2 | icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock | icefog72/IceDrinkNameNotFoundRP-7b-Model_Stock | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-09-15 |  | mradermacher/IceDrinkNameNotFoundRP-7b-Model_Stock-i1-GGUF,mradermacher/IceDrink |  |
| open_llm_leaderboard_v2 | icefog72/IceDrunkCherryRP-7b | icefog72/IceDrunkCherryV1RP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-09-24 |  | mradermacher/IceDrunkCherryV1RP-7b-i1-GGUF,mradermacher/IceDrunkCherryV1RP-7b-GG |  |
| open_llm_leaderboard_v2 | icefog72/IceDrunkenCherryRP-7b | icefog72/IceDrunkenCherryRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-21 |  | bartowski/IceDrunkenCherryRP-7b-GGUF,mradermacher/Ice0.40-20.11-RP-i1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.1 | jeffmeloy/Qwen2.5-7B-olm-v1.1 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-29 |  | mradermacher/Qwen2.5-7B-olm-v1.1-i1-GGUF,mradermacher/Qwen2.5-7B-olm-v1.1-GGUF,j |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.1 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.1 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-01 |  |  |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.2 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-01 |  |  |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.3 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.3 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-03 |  |  |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.4 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.4 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-16 |  | mradermacher/Qwen2.5-7B-nerd-uncensored-v1.4-i1-GGUF,mradermacher/Qwen2.5-7B-ner |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-16 |  | mradermacher/Qwen2.5-7B-nerd-uncensored-v1.5-i1-GGUF,mradermacher/Qwen2.5-7B-ner |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.7 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.7 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-16 |  | Huntingdonshire/Qwen2.5-7B-nerd-uncensored-v1.7-i1-GGUF,mradermacher/Qwen2.5-7B- |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.8 | jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.8 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-16 |  | featherless-ai-quants/jeffmeloy-Qwen2.5-7B-nerd-uncensored-v1.8-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.0 | jeffmeloy/Qwen2.5-7B-olm-v1.0 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-12 |  | mradermacher/Qwen2.5-7B-olm-v1.0-GGUF,featherless-ai-quants/jeffmeloy-Qwen2.5-7B |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.2 | jeffmeloy/Qwen2.5-7B-olm-v1.2 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-01 |  | mradermacher/Qwen2.5-7B-olm-v1.2-i1-GGUF,mradermacher/Qwen2.5-7B-olm-v1.2-GGUF,j |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.3 | jeffmeloy/Qwen2.5-7B-olm-v1.3 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-17 |  | jeffmeloy/Qwen2.5-7B-olm-v1.3-Q6_K-GGUF,mradermacher/Qwen2.5-7B-olm-v1.3-GGUF |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.4 | jeffmeloy/Qwen2.5-7B-olm-v1.4 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-30 |  | mradermacher/Qwen2.5-7B-olm-v1.4-i1-GGUF,mradermacher/Qwen2.5-7B-olm-v1.4-GGUF,j |  |
| open_llm_leaderboard_v2 | jeffmeloy/Qwen2.5-7B-olm-v1.5 | jeffmeloy/Qwen2.5-7B-olm-v1.5 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-27 |  | mradermacher/Qwen2.5-7B-olm-v1.5-i1-GGUF,mradermacher/Qwen2.5-7B-olm-v1.5-GGUF |  |
| open_llm_leaderboard_v2 | jeffmeloy/jeffmeloy_Qwen2.5-7B-minperplexity-1 | jeffmeloy/Qwen2.5-7B-minperplexity-1 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-27 |  | mradermacher/jeffmeloy_Qwen2.5-7B-minperplexity-1-GGUF,mradermacher/jeffmeloy_Qw |  |
| open_llm_leaderboard_v2 | jieliu/Storm-7B | jieliu/Storm-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-25 |  | mradermacher/Storm-7B-i1-GGUF,mradermacher/Storm-7B-GGUF,tensorblock/Storm-7B-GG |  |
| open_llm_leaderboard_v2 | aloobun/d-SmolLM2-360M | aloobun/d-SmolLM2-360M | hf_id | text-generation | 0.362 | apache-2.0 | 2024-11-20 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/MoE-Girl-1BA-7BT | allura-org/MoE-Girl-1BA-7BT | hf_id | text-generation | 6.919 | apache-2.0 | 2024-10-08 |  | allura-org/MoE-Girl-1BA-7BT-GGUF,mradermacher/MoE-Girl-1BA-7BT-i1-GGUF,mradermac |  |
| open_llm_leaderboard_v2 | allura-org/Teleut-7b | allura-org/Teleut-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-24 |  | bartowski/Teleut-7b-GGUF,mradermacher/Teleut-7b-i1-GGUF,mradermacher/Teleut-7b-G |  |
| open_llm_leaderboard_v2 | aloobun/Meta-Llama-3-7B-28Layers | aloobun/Meta-Llama-3-7B-28Layers | hf_id | text-generation | 7.158 | llama3 | 2024-05-10 |  | mradermacher/Meta-Llama-3-7B-28Layers-GGUF |  |
| open_llm_leaderboard_v2 | allura-org/L3.1-8b-RP-Ink | allura-org/L3.1-8b-RP-Ink | hf_id |  | 8.03 | llama3.1 | 2025-01-26 |  |  |  |
| open_llm_leaderboard_v2 | anakin87/gemma-2b-orpo | anakin87/gemma-2b-orpo | hf_id | text-generation | 2.506 | other | 2024-03-24 |  | mradermacher/gemma-2b-orpo-GGUF,mradermacher/gemma-2b-orpo-i1-GGUF,Felladrin/ggu |  |
| open_llm_leaderboard_v2 | ZeroXClem/Qwen2.5-7B-HomerCreative-Mix | ZeroXClem/Qwen2.5-7B-HomerCreative-Mix | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-21 |  | mradermacher/Qwen2.5-7B-HomerCreative-Mix-i1-GGUF,mradermacher/Qwen2.5-7B-HomerC |  |
| open_llm_leaderboard_v2 | ZeroXClem/L3-Aspire-Heart-Matrix-8B | ZeroXClem/L3-Aspire-Heart-Matrix-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-21 |  | mradermacher/L3-Aspire-Heart-Matrix-8B-i1-GGUF,mradermacher/L3.1-Aspire-Heart-Ma |  |
| open_llm_leaderboard_v2 | ZeroXClem/Llama-3.1-8B-AthenaSky-MegaMix | ZeroXClem/Llama-3.1-8B-AthenaSky-MegaMix | hf_id | text-generation | 8.03 | apache-2.0 | 2025-03-11 |  | mradermacher/Llama-3.1-8B-AthenaSky-MegaMix-i1-GGUF,mradermacher/Llama-3.1-8B-At |  |
| open_llm_leaderboard_v2 | ZeroXClem/Llama-3.1-8B-RainbowLight-EtherealMix | ZeroXClem/Llama-3.1-8B-RainbowLight-EtherealMix | hf_id | text-generation | 8.03 | apache-2.0 | 2025-03-10 |  | mradermacher/Llama-3.1-8B-RainbowLight-EtherealMix-i1-GGUF,MaziyarPanahi/Llama-3 |  |
| open_llm_leaderboard_v2 | ZeroXClem/Llama-3.1-8B-SpecialTitanFusion | ZeroXClem/Llama-3.1-8B-SpecialTitanFusion | hf_id | text-generation | 8.03 | apache-2.0 | 2025-03-11 |  | mradermacher/Llama-3.1-8B-SpecialTitanFusion-i1-GGUF,mradermacher/Llama-3.1-8B-S |  |
| open_llm_leaderboard_v2 | ZeroXClem/Llama-3.1-8B-SuperNova-EtherealHermes | ZeroXClem/Llama-3.1-8B-SuperNova-EtherealHermes | hf_id | text-generation | 8.03 | apache-2.0 | 2025-03-10 |  | mradermacher/Llama-3.1-8B-SuperNova-EtherealHermes-i1-GGUF,MaziyarPanahi/Llama-3 |  |
| open_llm_leaderboard_v2 | ZeroXClem/Llama-3.1-8B-SuperTulu-LexiNova | ZeroXClem/Llama-3.1-8B-SuperTulu-LexiNova | hf_id | text-generation | 8.03 | apache-2.0 | 2025-03-10 |  | mradermacher/Llama-3.1-8B-SuperTulu-LexiNova-i1-GGUF,mradermacher/Llama-3.1-8B-S |  |
| open_llm_leaderboard_v2 | ZeroXClem/Qwen-2.5-Aether-SlerpFusion-7B | ZeroXClem/Qwen-2.5-Aether-SlerpFusion-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-13 |  | mradermacher/Qwen-2.5-Aether-SlerpFusion-7B-i1-GGUF,mradermacher/Qwen-2.5-Aether |  |
| open_llm_leaderboard_v2 | ZeroXClem/Qwen2.5-7B-CelestialHarmony-1M | ZeroXClem/Qwen2.5-7B-CelestialHarmony-1M | hf_id | text-generation | 7.613 | mit | 2025-01-30 |  | mradermacher/Qwen2.5-7B-CelestialHarmony-1M-i1-GGUF,mradermacher/Qwen2.5-7B-Cele |  |
| open_llm_leaderboard_v2 | ZeroXClem/Qwen2.5-7B-HomerAnvita-NerdMix | ZeroXClem/Qwen2.5-7B-HomerAnvita-NerdMix | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-21 |  | mradermacher/Qwen2.5-7B-HomerAnvita-NerdMix-i1-GGUF,MaziyarPanahi/Qwen2.5-7B-Hom |  |
| open_llm_leaderboard_v2 | Yuma42/Llama3.1-SuperHawk-8B | Yuma42/Llama3.1-SuperHawk-8B | hf_id |  | 8.03 | llama3.1 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | ZeroXClem/Qwen2.5-7B-Qandora-CySec | ZeroXClem/Qwen2.5-7B-Qandora-CySec | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-12 |  | mradermacher/Qwen2.5-7B-Qandora-CySec-GGUF,ZeroXClem/Qwen2.5-7B-Qandora-CySec-Q6 |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-0.5B-SLERP-V3 | Youlln/ECE-PRYMMAL-0.5B-SLERP-V3 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-22 |  | mradermacher/ECE-PRYMMAL-0.5B-SLERP-V3-GGUF |  |
| open_llm_leaderboard_v2 | Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview | Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-25 |  | mradermacher/Qwen2.5-Dyanka-7B-Preview-GGUF,tensorblock/Qwen2.5-Dyanka-7B-Previe |  |
| open_llm_leaderboard_v2 | Youlln/2PRYMMAL-Yi1.5-6B-SLERP | Youlln/ECE-ILAB-Yi1.5-6B-SLERP | hf_id | text-generation | 6.061 | apache-2.0 | 2024-09-22 |  | mradermacher/ECE-ILAB-Yi1.5-6B-SLERP-i1-GGUF,mradermacher/2PRYMMAL-Yi1.5-6B-SLER |  |
| open_llm_leaderboard_v2 | Youlln/3PRYMMAL-PHI3-3B-SLERP | Youlln/3PRYMMAL-PHI3-3B-SLERP | hf_id | text-generation | 3.0 | apache-2.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | Youlln/4PRYMMAL-GEMMA2-9B-SLERP | Youlln/4PRYMMAL-GEMMA2-9B-SLERP | hf_id | text-generation | 9.242 | apache-2.0 | 2024-09-23 |  | mradermacher/4PRYMMAL-GEMMA2-9B-SLERP-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-0.5B-FT-V3 | Youlln/ECE-PRYMMAL-0.5B-FT-V3 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-16 |  | mradermacher/ECE-PRYMMAL-0.5B-FT-V3-GGUF,mradermacher/ECE-PRYMMAL-0.5B-FT-V3-i1- |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-0.5B-FT-V3-MUSR | Youlln/ECE-PRYMMAL-0.5B-FT-V3-MUSR | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-21 |  | mradermacher/ECE-PRYMMAL-0.5B-FT-V3-MUSR-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-0.5B-FT-V4-MUSR | Youlln/ECE-PRYMMAL-0.5B-FT-V4-MUSR | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-21 |  | mradermacher/ECE-PRYMMAL-0.5B-FT-V4-MUSR-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-0.5B-SLERP-V2 | Youlln/ECE-PRYMMAL-0.5B-SLERP-V2 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-22 |  | mradermacher/ECE-PRYMMAL-0.5B-SLERP-V2-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-YL-1B-SLERP-V1 | Youlln/ECE-PRYMMAL-YL-1B-SLERP-V1 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-08 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V1-GGUF,Novaciano/QWEN2.5-1.5b-PRYMMAL-Resi |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-YL-1B-SLERP-V2 | Youlln/ECE-PRYMMAL-YL-1B-SLERP-V2 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-08 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V2-GGUF,IntelligentEstate/EdgeRunner-Baby_P |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL-YL-7B-SLERP-V4 | Youlln/ECE-PRYMMAL-YL-7B-SLERP-V4 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-06 |  | mradermacher/ECE-PRYMMAL-YL-7B-SLERP-V4-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL0.5-FT | Youlln/ECE-PRYMMAL0.5-FT | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-02 |  | mradermacher/ECE-PRYMMAL0.5-FT-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE-Qwen0.5B-FT-V2 | Youlln/ECE-Qwen0.5B-FT-V2 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-11 |  | mradermacher/ECE-Qwen0.5B-FT-V2-GGUF |  |
| open_llm_leaderboard_v2 | Youlln/ECE.EIFFEIL.ia-0.5B-SLERP | Youlln/ECE.EIFFEIL.ia-0.5B-SLERP | hf_id | text-generation | 0.63 | apache-2.0 | 2024-10-14 |  | mradermacher/ECE.EIFFEIL.ia-0.5B-SLERP-GGUF,mradermacher/ECE.EIFFEIL.ia-0.5B-SLE |  |
| open_llm_leaderboard_v2 | Yuma42/KangalKhan-RawRuby-7B | Yuma42/KangalKhan-RawRuby-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-17 |  | mradermacher/KangalKhan-RawRuby-7B-i1-GGUF,mradermacher/KangalKhan-RawRuby-7B-GG |  |
| open_llm_leaderboard_v2 | Yuma42/Llama3.1-IgneousIguana-8B | Yuma42/Llama3.1-IgneousIguana-8B | hf_id |  | 8.03 | llama3.1 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | akjindal53244/Llama-3.1-Storm-8B | akjindal53244/Llama-3.1-Storm-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-08-12 |  | legraphista/Llama-3.1-Storm-8B-IMat-GGUF,bartowski/Llama-3.1-Storm-8B-GGUF,mrade |  |
| open_llm_leaderboard_v2 | agentlans/Llama3.1-Daredevilish | agentlans/Llama3.1-Daredevilish | hf_id |  | 8.03 | llama3.1 | 2025-01-22 |  |  |  |
| open_llm_leaderboard_v2 | adriszmar/QAIMath-Qwen2.5-7B-TIES | adriszmar/QAIMath-Qwen2.5-7B-TIES | hf_id |  | 7.616 | apache-2.0 | 2024-10-27 |  |  |  |
| open_llm_leaderboard_v2 | agentlans/Gemma2-9B-AdvancedFuse | agentlans/Gemma2-9B-AdvancedFuse | hf_id | text-generation | 9.242 | gemma | 2025-01-03 |  |  |  |
| open_llm_leaderboard_v2 | agentlans/Llama-3.2-1B-Instruct-CrashCourse12K | agentlans/Llama-3.2-1B-Instruct-CrashCourse12K | hf_id |  | 1.236 | llama3.2 | 2025-01-05 |  |  |  |
| open_llm_leaderboard_v2 | agentlans/Llama3.1-Daredevilish-Instruct | agentlans/Llama3.1-Daredevilish-Instruct | hf_id |  | 8.03 | llama3.1 | 2025-01-22 |  |  |  |
| open_llm_leaderboard_v2 | agentlans/Llama3.1-LexiHermes-SuperStorm | agentlans/Llama3.1-LexiHermes-SuperStorm | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-12 |  | mradermacher/Llama3.1-LexiHermes-SuperStorm-i1-GGUF,mradermacher/Llama3.1-LexiHe |  |
| open_llm_leaderboard_v2 | agentlans/Llama3.1-SuperDeepFuse | agentlans/Llama3.1-SuperDeepFuse | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-20 |  | featherless-ai-quants/agentlans-Llama3.1-SuperDeepFuse-GGUF,anester/Llama3.1-Sup |  |
| open_llm_leaderboard_v2 | agentlans/Llama3.1-SuperDeepFuse-CrashCourse12K | agentlans/Llama3.1-SuperDeepFuse-CrashCourse12K | hf_id |  | 8.03 | llama3.1 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | agentlans/Qwen2.5-0.5B-Instruct-CrashCourse-dropout | agentlans/Qwen2.5-0.5B-Instruct-CrashCourse-dropout | hf_id |  | 0.494 | apache-2.0 | 2025-01-01 |  |  |  |
| open_llm_leaderboard_v2 | cpayne1303/cp2024 | cpayne1303/cp2024 | hf_id | text-generation | 0.031 | apache-2.0 | 2024-11-26 |  |  |  |
| open_llm_leaderboard_v2 | cpayne1303/cp2024-instruct | cpayne1303/cp2024-instruct | hf_id | text-generation | 0.031 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | cpayne1303/llama-43m-beta | cpayne1303/llama-43m-beta | hf_id | text-generation | 0.043 | apache-2.0 | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | chujiezheng/Llama-3-Instruct-8B-SimPO-ExPO | chujiezheng/Llama-3-Instruct-8B-SimPO-ExPO | hf_id | text-generation | 8.03 | llama3 | 2024-05-26 |  | mradermacher/Llama-3-Instruct-8B-SimPO-ExPO-i1-GGUF,QuantFactory/Llama-3-Instruc |  |
| open_llm_leaderboard_v2 | byroneverson/Yi-1.5-9B-Chat-16K-abliterated | byroneverson/Yi-1.5-9B-Chat-16K-abliterated | hf_id | text-generation | 8.829 | apache-2.0 | 2024-09-03 |  | mradermacher/Yi-1.5-9B-Chat-16K-abliterated-i1-GGUF,mradermacher/Yi-1.5-9B-Chat- |  |
| open_llm_leaderboard_v2 | byroneverson/Yi-1.5-9B-Chat-abliterated | byroneverson/Yi-1.5-9B-Chat-abliterated | hf_id | text-generation | 8.829 | apache-2.0 | 2024-09-04 |  | mradermacher/Yi-1.5-9B-Chat-abliterated-i1-GGUF,mradermacher/Yi-1.5-9B-Chat-abli |  |
| open_llm_leaderboard_v2 | carsenk/phi3.5_mini_exp_825_uncensored | carsenk/phi3.5_mini_exp_825_uncensored | hf_id | text-generation | 3.821 | apache-2.0 | 2024-08-29 |  | MaziyarPanahi/phi3.5_mini_exp_825_uncensored-GGUF |  |
| open_llm_leaderboard_v2 | cckm/tinymistral_950m | cckm/tinymistral_950m | hf_id | text-generation | 0.955 | mit | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | cgato/TheSalt-L3-8b-v0.3.2 | cgato/TheSalt-L3-8b-v0.3.2 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-18 |  | mradermacher/TheSalt-L3-8b-v0.3.2-i1-GGUF,mradermacher/TheSalt-L3-8b-v0.3.2-GGUF |  |
| open_llm_leaderboard_v2 | chargoddard/prometheus-2-llama-3-8b | chargoddard/prometheus-2-llama-3-8b | hf_id | text-generation | 8.03 | apache-2.0 | 2024-05-26 |  | mradermacher/prometheus-2-llama-3-8b-i1-GGUF,mradermacher/prometheus-2-llama-3-8 |  |
| open_llm_leaderboard_v2 | cpayne1303/smallcp2024 | cpayne1303/smallcp2024 | hf_id | text-generation | 0.002 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | chujiezheng/Mistral7B-PairRM-SPPO-ExPO | chujiezheng/Mistral7B-PairRM-SPPO-ExPO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | mradermacher/Mistral7B-PairRM-SPPO-ExPO-GGUF,tensorblock/Mistral7B-PairRM-SPPO-E |  |
| open_llm_leaderboard_v2 | cluebbers/Llama-3.1-8B-paraphrase-type-generation-apty-ipo | cluebbers/Llama-3.1-8B-paraphrase-type-generation-apty-ipo | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-14 |  | mradermacher/Llama-3.1-8B-paraphrase-type-generation-apty-ipo-GGUF |  |
| open_llm_leaderboard_v2 | cluebbers/Llama-3.1-8B-paraphrase-type-generation-apty-sigmoid | cluebbers/Llama-3.1-8B-paraphrase-type-generation-apty-sigmoid | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-15 |  | mradermacher/Llama-3.1-8B-paraphrase-type-generation-apty-sigmoid-GGUF |  |
| open_llm_leaderboard_v2 | cluebbers/Llama-3.1-8B-paraphrase-type-generation-etpc | cluebbers/Llama-3.1-8B-paraphrase-type-generation-etpc | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-04 |  | mradermacher/Llama-3.1-8B-paraphrase-type-generation-etpc-GGUF |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Llama-3-8B-Instruct | dnhkng/RYS-Llama-3-8B-Instruct | hf_id |  | 8.248 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | dfurman/Llama-3-8B-Orpo-v0.1 | dfurman/Llama-3-8B-Orpo-v0.1 | hf_id | text-generation | 8.03 | llama3 | 2024-04-26 |  | mradermacher/Llama-3-8B-Orpo-v0.1-i1-GGUF,mradermacher/Llama-3-8B-Orpo-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | dicta-il/dictalm2.0 | dicta-il/dictalm2.0 | hf_id | text-generation | 7.251 | apache-2.0 | 2024-04-10 |  | dicta-il/dictalm2.0-instruct-GGUF,mradermacher/dictalm2.0-GGUF,tensorblock/dicta |  |
| open_llm_leaderboard_v2 | dicta-il/dictalm2.0-instruct | dicta-il/dictalm2.0-instruct | hf_id | text-generation | 7.251 | apache-2.0 | 2024-04-14 |  | mradermacher/dictalm2.0-instruct-GGUF,yonicc/lhg-extractor-dictalm-gguf,tensorbl |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Llama-3.1-8B-Instruct | dnhkng/RYS-Llama-3.1-8B-Instruct | hf_id |  | 8.685 | mit | 2024-08-08 |  |  |  |
| open_llm_leaderboard_v2 | dreamgen/WizardLM-2-7B | dreamgen/WizardLM-2-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-16 |  | featherless-ai-quants/dreamgen-WizardLM-2-7B-GGUF |  |
| open_llm_leaderboard_v2 | cstr/llama3.1-8b-spaetzle-v90 | cstr/llama3.1-8b-spaetzle-v90 | hf_id |  | 8.03 | llama3 | 2024-09-15 |  |  |  |
| open_llm_leaderboard_v2 | awnr/Mistral-7B-v0.1-signtensors-5-over-16 | awnr/Mistral-7B-v0.1-signtensors-5-over-16 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-29 |  |  |  |
| open_llm_leaderboard_v2 | ashercn97/a1-v002 | ashercn97/a1-v002 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-29 |  |  |  |
| open_llm_leaderboard_v2 | athirdpath/Llama-3.1-Instruct_NSFW-pretrained_e1-plus_reddit | athirdpath/Llama-3.1-Instruct_NSFW-pretrained_e1-plus_reddit | hf_id | text-generation | 8.03 | apache-2.0 | 2024-07-30 |  | mradermacher/Llama-3.1-Instruct_NSFW-pretrained_e1-plus_reddit-i1-GGUF,featherle |  |
| open_llm_leaderboard_v2 | awnr/Mistral-7B-v0.1-signtensors-1-over-2 | awnr/Mistral-7B-v0.1-signtensors-1-over-2 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-06-27 |  |  |  |
| open_llm_leaderboard_v2 | awnr/Mistral-7B-v0.1-signtensors-1-over-4 | awnr/Mistral-7B-v0.1-signtensors-1-over-4 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-29 |  | featherless-ai-quants/awnr-Mistral-7B-v0.1-signtensors-1-over-4-GGUF |  |
| open_llm_leaderboard_v2 | awnr/Mistral-7B-v0.1-signtensors-3-over-8 | awnr/Mistral-7B-v0.1-signtensors-3-over-8 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-29 |  |  |  |
| open_llm_leaderboard_v2 | awnr/Mistral-7B-v0.1-signtensors-7-over-16 | awnr/Mistral-7B-v0.1-signtensors-7-over-16 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-29 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v3-9b-chatml | anthracite-org/magnum-v3-9b-chatml | hf_id | text-generation | 9.242 | gemma | 2024-08-27 |  | bartowski/magnum-v3-9b-chatml-GGUF,mradermacher/magnum-v3-9b-chatml-i1-GGUF,mrad |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v3-9b-customgemma2 | anthracite-org/magnum-v3-9b-customgemma2 | hf_id |  | 9.242 | gemma | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v4-9b | anthracite-org/magnum-v4-9b | hf_id | text-generation | 9.242 | gemma | 2024-10-20 |  | bartowski/magnum-v4-9b-GGUF,Naphula/magnum-v4-9b-abliterated-GGUF,mradermacher/m |  |
| open_llm_leaderboard_v2 | apple/DCLM-7B | apple/DCLM-7B | hf_id |  | 6.89 | apple-ascl | 2024-07-11 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Arcee-Spark | arcee-ai/Arcee-Spark | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-22 |  | mradermacher/Arcee-Spark-i1-GGUF,mradermacher/Arcee-Spark-GGUF,featherless-ai-qu |  |
| open_llm_leaderboard_v2 | arcee-ai/Llama-3.1-SuperNova-Lite | arcee-ai/Llama-3.1-SuperNova-Lite | hf_id | text-generation | 8.03 | llama3 | 2024-09-10 |  | legraphista/Llama-3.1-SuperNova-Lite-IMat-GGUF,QuantFactory/Baldur-8B-GGUF,barto |  |
| open_llm_leaderboard_v2 | arcee-ai/Llama-Spark | arcee-ai/Llama-Spark | hf_id | text-generation | 8.03 | llama3 | 2024-07-26 |  | mradermacher/Llama-Spark-i1-GGUF,mradermacher/Llama-Spark-GGUF,tensorblock/Llama |  |
| open_llm_leaderboard_v2 | arcee-ai/raspberry-3B | arcee-ai/raspberry-3B | hf_id | text-generation | 3.086 | other | 2024-10-05 |  | bartowski/raspberry-3B-GGUF,mradermacher/raspberry-3B-GGUF,MaziyarPanahi/raspber |  |
| open_llm_leaderboard_v2 | braindao/DeepSeek-R1-Distill-Qwen-7B-ORPO-Uncensored | braindao/DeepSeek-R1-Distill-Qwen-7B-ORPO-Uncensored | hf_id | text-generation | 7.616 | apache-2.0 | 2025-03-13 |  | mradermacher/DeepSeek-R1-Distill-Qwen-7B-ORPO-Uncensored-i1-GGUF,mradermacher/De |  |
| open_llm_leaderboard_v2 | braindao/iq-code-evmind-0.5b | braindao/iq-code-evmind-0.5b | hf_id | text-generation | 0.494 | apache-2.0 | 2024-12-23 |  | mradermacher/iq-code-evmind-0.5b-GGUF,mradermacher/iq-code-evmind-0.5b-i1-GGUF |  |
| open_llm_leaderboard_v2 | brgx53/3Bgeneral-ECE-PRYMMAL-Martial | brgx53/3Bgeneral-ECE-PRYMMAL-Martial | hf_id | text-generation | 3.821 | apache-2.0 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | brgx53/3Bgeneralv2-ECE-PRYMMAL-Martial | brgx53/3Blarenegv3-ECE-PRYMMAL-Martial | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-08 |  | mradermacher/3Blarenegv3-ECE-PRYMMAL-Martial-i1-GGUF,mradermacher/3Blarenegv3-EC |  |
| open_llm_leaderboard_v2 | brgx53/3Blareneg-ECE-PRYMMAL-Martial | brgx53/3Blareneg-ECE-PRYMMAL-Martial | hf_id | text-generation | 3.821 | apache-2.0 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | brgx53/3Blarenegv2-ECE-PRYMMAL-Martial | brgx53/3Blarenegv2-ECE-PRYMMAL-Martial | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-08 |  | mradermacher/3Blarenegv2-ECE-PRYMMAL-Martial-GGUF |  |
| open_llm_leaderboard_v2 | meditsolutions/SmolLM2-MedIT-Upscale-2B | meditsolutions/SmolLM2-MedIT-Upscale-2B | hf_id |  | 2.114 | apache-2.0 | 2024-12-02 |  |  |  |
| open_llm_leaderboard_v2 | beomi/gemma-mling-7b | beomi/gemma-mling-7b | hf_id | text-generation | 8.538 | other | 2024-04-15 |  | tensorblock/gemma-mling-7b-GGUF |  |
| open_llm_leaderboard_v2 | siqi00/Mistral-7B-DFT | siqi00/Mistral-7B-DFT | hf_id | text-generation | 7.242 | apache-2.0 | 2025-02-05 |  | mradermacher/Mistral-7B-DFT-GGUF |  |
| open_llm_leaderboard_v2 | siqi00/Mistral-7B-DFT2 | siqi00/Mistral-7B-DFT2 | hf_id | text-generation | 7.242 | apache-2.0 | 2025-02-09 |  |  |  |
| open_llm_leaderboard_v2 | skymizer/Llama2-7b-sft-chat-custom-template-dpo | skymizer/Llama2-7b-sft-chat-custom-template-dpo | hf_id | text-generation | 6.738 | llama2 | 2024-06-11 |  |  |  |
| open_llm_leaderboard_v2 | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbc-213steps | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbc-213steps | hf_id | text-generation | 7.242 | apache-2.0 | 2024-10-02 |  |  |  |
| open_llm_leaderboard_v2 | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbo-180steps | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbo-180steps | hf_id | text-generation | 7.242 | apache-2.0 | 2024-10-02 |  |  |  |
| open_llm_leaderboard_v2 | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbr-180steps | sonthenguyen/zephyr-sft-bnb-4bit-DPO-mtbr-180steps | hf_id | text-generation | 7.242 | apache-2.0 | 2024-10-02 |  |  |  |
| open_llm_leaderboard_v2 | sci-m-wang/Mistral-7B-Instruct-sa-v0.1 | sci-m-wang/Mistral-7B-Instruct-sa-v0.1 | hf_id |  | 7.0 | other | 2024-05-31 |  |  |  |
| open_llm_leaderboard_v2 | sabersalehk/Llama3-SimPO | sabersalehk/Llama3-SimPO | hf_id |  | 8.03 | mit | 2024-12-02 |  |  |  |
| open_llm_leaderboard_v2 | sabersalehk/Llama3_001_200 | sabersalehk/Llama3_001_200 | hf_id |  | 8.03 | mit | 2024-12-03 |  |  |  |
| open_llm_leaderboard_v2 | sabersalehk/Llama3_01_300 | sabersalehk/Llama3_01_300 | hf_id |  | 8.03 | mit | 2024-12-03 |  |  |  |
| open_llm_leaderboard_v2 | saishf/Neural-SOVLish-Devil-8B-L3 | saishf/Neural-SOVLish-Devil-8B-L3 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-05-28 |  | mradermacher/Neural-SOVLish-Devil-8B-L3-i1-GGUF,QuantFactory/Neural-SOVLish-Devi |  |
| open_llm_leaderboard_v2 | sakaltcommunity/sakaltum-7b | sakaltcommunity/sakaltum-7b | hf_id | text-generation | 7.242 | mit | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | sam-paech/Delirium-v1 | sam-paech/Delirium-v1 | hf_id | text-generation | 9.242 | gemma | 2024-10-17 |  | Naphula/Delirium-v1-abliterated-GGUF,mradermacher/Delirium-v1-GGUF,mradermacher/ |  |
| open_llm_leaderboard_v2 | sarvamai/OpenHathi-7B-Hi-v0.1-Base | sarvamai/OpenHathi-7B-Hi-v0.1-Base | hf_id | text-generation | 6.87 | llama2 | 2023-12-13 |  |  |  |
| open_llm_leaderboard_v2 | sci-m-wang/deepseek-llm-7b-chat-sa-v0.1 | sci-m-wang/deepseek-llm-7b-chat-sa-v0.1 | hf_id |  | 7.0 | other | 2024-05-31 |  |  |  |
| open_llm_leaderboard_v2 | sethuiyer/Llamaverse-3.1-8B-Instruct | sethuiyer/Llamaverse-3.1-8B-Instruct | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-14 |  | mradermacher/Llamaverse-3.1-8B-Instruct-i1-GGUF,mradermacher/Llamaverse-3.1-8B-I |  |
| open_llm_leaderboard_v2 | sethuiyer/Qwen2.5-7B-Anvita | sethuiyer/Qwen2.5-7B-Anvita | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-11 |  | djuna/Qwen2.5-7B-Anvita-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | shadowml/BeagSake-7B | shadowml/BeagSake-7B | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-01-31 |  | mradermacher/BeagSake-7B-i1-GGUF,mradermacher/BeagSake-7B-GGUF,tensorblock/BeagS |  |
| open_llm_leaderboard_v2 | shyamieee/Padma-v7.0 | shyamieee/Padma-v7.0 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-06-26 |  | mradermacher/Padma-v7.0-GGUF |  |
| open_llm_leaderboard_v2 | silma-ai/SILMA-9B-Instruct-v1.0 | silma-ai/SILMA-9B-Instruct-v1.0 | hf_id | text-generation | 9.242 | gemma | 2024-08-17 |  | bartowski/SILMA-9B-Instruct-v1.0-GGUF,mradermacher/SILMA-9B-Instruct-v1.0-i1-GGU |  |
| open_llm_leaderboard_v2 | suayptalha/Clarus-7B-v0.2 | suayptalha/Clarus-7B-v0.2 | hf_id | text-generation | 7.613 | mit | 2025-02-24 |  | mradermacher/Clarus-7B-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | streamerbtw1002/Nexuim-R1-7B-Instruct | streamerbtw1002/Nexuim-R1-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2025-03-11 |  | mradermacher/Nexuim-R1-7B-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | stupidity-ai/Llama-3-8B-Instruct-MultiMoose | stupidity-ai/Llama-3-8B-Instruct-MultiMoose | hf_id | text-generation | 8.03 | llama3 | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Clarus-7B-v0.1 | suayptalha/Clarus-7B-v0.1 | hf_id | text-generation | 7.616 | mit | 2025-02-24 |  | mradermacher/Clarus-7B-v0.1-i1-GGUF,mradermacher/Clarus-7B-v0.1-GGUF,MaziyarPana |  |
| open_llm_leaderboard_v2 | suayptalha/Clarus-7B-v0.3 | suayptalha/Clarus-7B-v0.3 | hf_id | text-generation | 7.616 | mit | 2025-02-28 |  | mradermacher/Clarus-7B-v0.3-i1-GGUF,mradermacher/Clarus-7B-v0.3-GGUF,MaziyarPana |  |
| open_llm_leaderboard_v2 | suayptalha/Falcon3-Jessi-v0.4-7B-Slerp | suayptalha/Falcon3-Jessi-v0.4-7B-Slerp | hf_id | text-generation | 7.456 | other | 2025-01-20 |  | mradermacher/Falcon3-Jessi-v0.4-7B-Slerp-i1-GGUF,mradermacher/Falcon3-Jessi-v0.4 |  |
| open_llm_leaderboard_v2 | suayptalha/HomerCreativeAnvita-Mix-Qw7B | suayptalha/HomerCreativeAnvita-Mix-Qw7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-22 |  | mradermacher/HomerCreativeAnvita-Mix-Qw7B-i1-GGUF,mradermacher/HomerCreativeAnvi |  |
| open_llm_leaderboard_v2 | suayptalha/Rombos-2.5-T.E-8.1 | suayptalha/Rombos-2.5-T.E-8.1 | hf_id | text-generation | 7.616 | cc-by-nc-sa-4.0 | 2024-11-16 |  | mradermacher/Rombos-2.5-T.E-8.1-GGUF,mradermacher/Rombos-2.5-T.E-8.1-i1-GGUF |  |
| open_llm_leaderboard_v2 | sumink/flflmillama | sumink/flflmillama | hf_id |  | 3.213 |  | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | spmurrayzzz/Mistral-Syndicate-7B | spmurrayzzz/Mistral-Syndicate-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2023-12-30 |  | mradermacher/Mistral-Syndicate-7B-i1-GGUF,mradermacher/Mistral-Syndicate-7B-GGUF |  |
| open_llm_leaderboard_v2 | sabersalehk/Llama3-001-300 | sabersalehk/Llama3-001-300 | hf_id |  | 8.03 | mit | 2024-12-03 |  |  |  |
| open_llm_leaderboard_v2 | pszemraj/Llama-3-6.3b-v0.1 | pszemraj/Llama-3-6.3b-v0.1 | hf_id | text-generation | 6.285 | llama3 | 2024-05-17 |  | mradermacher/Llama-3-6.3b-v0.1-i1-GGUF,mradermacher/Llama-3-6.3b-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | pszemraj/Mistral-v0.3-6B | pszemraj/Mistral-v0.3-6B | hf_id | text-generation | 5.939 | apache-2.0 | 2024-05-25 |  | mradermacher/Mistral-v0.3-6B-i1-GGUF,mradermacher/Mistral-v0.3-6B-GGUF |  |
| open_llm_leaderboard_v2 | qingy2024/Benchmaxx-Llama-3.2-1B-Instruct | qingy2024/Benchmaxx-Llama-3.2-1B-Instruct | hf_id |  | 1.236 |  | 2025-02-22 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-8B-Distill-CoT | prithivMLmods/Llama-8B-Distill-CoT | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-21 |  | mradermacher/Llama-8B-Distill-CoT-i1-GGUF,MaziyarPanahi/Llama-8B-Distill-CoT-GGU |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-Express.1-Math | prithivMLmods/Llama-Express.1-Math | hf_id | text-generation | 1.236 | llama3.2 | 2025-01-21 |  | mradermacher/Llama-Express.1-Math-GGUF |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-LCoT2-7B-Instruct | prithivMLmods/QwQ-LCoT2-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-20 |  | mradermacher/QwQ-LCoT2-7B-Instruct-i1-GGUF,mradermacher/QwQ-LCoT2-7B-Instruct-GG |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-R1-Distill-1.5B-CoT | prithivMLmods/QwQ-R1-Distill-1.5B-CoT | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-21 |  | mradermacher/QwQ-R1-Distill-1.5B-CoT-i1-GGUF,mradermacher/QwQ-R1-Distill-1.5B-Co |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-R1-Distill-7B-CoT | prithivMLmods/QwQ-R1-Distill-7B-CoT | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-21 |  | mradermacher/QwQ-R1-Distill-7B-CoT-i1-GGUF,mradermacher/QwQ-R1-Distill-7B-CoT-GG |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-3b | rombodawg/Rombos-LLM-V2.5-Qwen-3b | hf_id |  | 3.0 | other | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-7b | rombodawg/Rombos-LLM-V2.5-Qwen-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-06 |  | bartowski/Replete-LLM-V2.5-Qwen-7b-GGUF,mradermacher/Rombos-LLM-V2.5-Qwen-7b-i1- |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5.1-Qwen-3b | rombodawg/Rombos-LLM-V2.5.1-Qwen-3b | hf_id |  | 3.397 | other | 2024-10-08 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/rombos_Replete-Coder-Instruct-8b-Merged | rombodawg/rombos_Replete-Coder-Instruct-8b-Merged | hf_id |  | 8.03 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/rombos_Replete-Coder-Llama3-8B | rombodawg/rombos_Replete-Coder-Llama3-8B | hf_id | text-generation | 8.03 | other | 2024-10-06 |  | mradermacher/rombos_Replete-Coder-Llama3-8B-GGUF,mradermacher/rombos_Replete-Cod |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-CPO | sabersaleh/Llama2-7B-CPO | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-IPO | sabersaleh/Llama2-7B-IPO | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-KTO | sabersaleh/Llama2-7B-KTO | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-SPO | sabersaleh/Llama2-7B-aligned | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-SimPO | sabersaleh/Llama2-7B-SimPO | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama3 | sabersaleh/Llama3 | hf_id |  | 8.03 | mit | 2024-11-29 |  |  |  |
| open_llm_leaderboard_v2 | qq8933/OpenLongCoT-Base-Gemma2-2B | di-zhang-fdu/OpenLongCoT-Base-Gemma2-2B | hf_id |  | 3.204 | other | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | rasyosef/Mistral-NeMo-Minitron-8B-Chat | rasyosef/Mistral-NeMo-Minitron-8B-Chat | hf_id | text-generation | 8.414 | other | 2024-08-26 |  | mradermacher/Mistral-NeMo-Minitron-8B-Chat-i1-GGUF,mradermacher/Mistral-NeMo-Min |  |
| open_llm_leaderboard_v2 | rasyosef/Phi-1_5-Instruct-v0.1 | rasyosef/Phi-1_5-Instruct-v0.1 | hf_id | text-generation | 1.415 | mit | 2024-07-24 |  | Felladrin/gguf-Q5_K_M-Phi-1_5-Instruct-v0.1 |  |
| open_llm_leaderboard_v2 | sumink/ftgpt | sumink/ftgpt | hf_id |  | 0.124 | mit | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | riaz/FineLlama-3.1-8B | riaz/FineLlama-3.1-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-Coder-V2.5-Qwen-7b | rombodawg/Rombos-Coder-V2.5-Qwen-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-28 |  | bartowski/Rombos-Coder-V2.5-Qwen-7b-GGUF,benhaotang/Rombos-Coder-V2.5-Qwen-7b-GG |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-0.5b | rombodawg/Rombos-LLM-V2.5-Qwen-0.5b | hf_id |  | 0.5 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-1.5b | rombodawg/Rombos-LLM-V2.5-Qwen-1.5b | hf_id |  | 1.5 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | yam-peleg/Hebrew-Mistral-7B | yam-peleg/Hebrew-Mistral-7B | hf_id | text-generation | 7.504 | apache-2.0 | 2024-04-26 |  | mradermacher/Hebrew-Mistral-7B-GGUF,QuantFactory/Hebrew-Mistral-7B-GGUF,tensorbl |  |
| open_llm_leaderboard_v2 | xinchen9/Llama3.1_8B_Instruct_CoT | xinchen9/Llama3.1_8B_Instruct_CoT | hf_id |  | 8.03 | apache-2.0 | 2024-09-16 |  |  |  |
| open_llm_leaderboard_v2 | xinchen9/Llama3.1_CoT | xinchen9/Llama3.1_CoT | hf_id |  | 8.03 | apache-2.0 | 2024-09-04 |  |  |  |
| open_llm_leaderboard_v2 | xinchen9/Llama3.1_CoT_V1 | xinchen9/Llama3.1_CoT_V1 | hf_id |  | 8.03 | apache-2.0 | 2024-09-06 |  |  |  |
| open_llm_leaderboard_v2 | xinchen9/Mistral-7B-CoT | xinchen9/Mistral-7B-CoT | hf_id |  | 7.242 | apache-2.0 | 2024-09-09 |  |  |  |
| open_llm_leaderboard_v2 | xwen-team/Xwen-7B-Chat | xwen-team/Xwen-7B-Chat | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-31 |  | xwen-team/Xwen-7B-Chat-i1-GGUF,mradermacher/Xwen-7B-Chat-i1-GGUF,mradermacher/Xw |  |
| open_llm_leaderboard_v2 | yam-peleg/Hebrew-Mistral-7B-200K | yam-peleg/Hebrew-Mistral-7B-200K | hf_id | text-generation | 7.504 | apache-2.0 | 2024-05-05 |  | mradermacher/Hebrew-Mistral-7B-200K-GGUF,itayl/Hebrew-Mistral-7B-200K-HeQ600-Q5_ |  |
| open_llm_leaderboard_v2 | yasserrmd/Text2SQL-1.5B | yasserrmd/Text2SQL-1.5B | hf_id | text-generation | 1.544 | apache-2.0 | 2025-03-06 |  | mradermacher/Text2SQL-1.5B-GGUF,yasserrmd/Text2SQL-1.5B-gguf,tensorblock/Text2SQ |  |
| open_llm_leaderboard_v2 | ylalain/ECE-PRYMMAL-YL-1B-SLERP-V8 | ylalain/ECE-PRYMMAL-YL-1B-SLERP-V8 | hf_id | text-generation | 1.357 | apache-2.0 | 2024-11-13 |  | mradermacher/ECE-PRYMMAL-YL-1B-SLERP-V8-GGUF |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-ORPO-jpn-it-abliterated-18 | ymcki/gemma-2-2b-ORPO-jpn-it-abliterated-18 | hf_id | text-generation | 2.614 | gemma | 2024-10-30 |  | mradermacher/gemma-2-2b-ORPO-jpn-it-abliterated-18-i1-GGUF,mradermacher/gemma-2- |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-zephyr-code-functionary-7b | uukuguy/speechless-zephyr-code-functionary-7b | hf_id | text-generation | 7.242 | apache-2.0 | 2024-01-23 |  | mradermacher/speechless-zephyr-code-functionary-7b-i1-GGUF,mradermacher/speechle |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-code-mistral-7b-v1.0 | uukuguy/speechless-code-mistral-7b-v1.0 | hf_id | text-generation | 7.0 | apache-2.0 | 2023-10-10 |  | TheBloke/speechless-code-mistral-7B-v1.0-GGUF,tensorblock/speechless-code-mistra |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-coder-ds-6.7b | uukuguy/speechless-coder-ds-6.7b | hf_id | text-generation | 6.7 | apache-2.0 | 2023-12-30 |  |  |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-instruct-mistral-7b-v0.2 | uukuguy/speechless-instruct-mistral-7b-v0.2 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-22 |  | mradermacher/speechless-instruct-mistral-7b-v0.2-i1-GGUF,mradermacher/speechless |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-mistral-dolphin-orca-platypus-samantha-7b | uukuguy/speechless-mistral-dolphin-orca-platypus-samantha-7b | hf_id | text-generation | 7.242 | llama2 | 2023-10-13 |  | TheBloke/speechless-mistral-dolphin-orca-platypus-samantha-7B-GGUF,mradermacher/ |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-jpn-it-abliterated-17 | ymcki/gemma-2-2b-jpn-it-abliterated-17 | hf_id | text-generation | 2.614 | gemma | 2024-10-16 |  | mradermacher/gemma-2-2b-jpn-it-abliterated-17-i1-GGUF,mradermacher/gemma-2-2b-jp |  |
| open_llm_leaderboard_v2 | vhab10/Llama-3.1-8B-Base-Instruct-SLERP | vhab10/Llama-3.1-8B-Base-Instruct-SLERP | hf_id | text-generation | 8.03 | mit | 2024-09-16 |  | mradermacher/Llama-3.1-8B-Base-Instruct-SLERP-GGUF |  |
| open_llm_leaderboard_v2 | vhab10/Llama-3.2-Instruct-3B-TIES | vhab10/Llama-3.2-Instruct-3B-TIES | hf_id | text-generation | 3.301 | mit | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/Merge-Mistral-Prometheus-7B | vicgalle/Merge-Mistral-Prometheus-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | mradermacher/Merge-Mistral-Prometheus-7B-i1-GGUF,mradermacher/Merge-Mistral-Prom |  |
| open_llm_leaderboard_v2 | wannaphong/KhanomTanLLM-Instruct | pythainlp/KhanomTanLLM-3B-Instruct | hf_id | text-generation | 3.447 | apache-2.0 | 2024-08-24 |  | mradermacher/KhanomTanLLM-Instruct-GGUF,wannaphong/KhanomTanLLM-3B-Instruct-Q2_K |  |
| open_llm_leaderboard_v2 | zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B | zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-31 |  | zelk12/Rv0.4DMv1t0.25Tt0.25-gemma-2-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | Artples/L-MChat-Small | Artples/L-MChat-Small | hf_id | text-generation | 2.78 | mit | 2024-04-11 |  | tensorblock/L-MChat-Small-GGUF,PJRM/L-MChat-Small-Q4_0-GGUF |  |
| open_llm_leaderboard_v2 | Aryanne/SuperHeart | Aryanne/SuperHeart | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-23 |  | mradermacher/SuperHeart-GGUF,mradermacher/SuperHeart-i1-GGUF |  |
| open_llm_leaderboard_v2 | AuraIndustries/Aura-4B | AuraIndustries/Aura-4B | hf_id |  | 4.513 | apache-2.0 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | AuraIndustries/Aura-8B | AuraIndustries/Aura-8B | hf_id |  | 8.03 | apache-2.0 | 2024-12-08 |  |  |  |
| open_llm_leaderboard_v2 | Azure99/Blossom-V6-7B | Azure99/Blossom-V6-7B | hf_id |  | 7.616 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MTMaMe-Merge_02012025163610-gemma-2-9B | zelk12/MTMaMe-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2025-01-16 |  | Otakadelic/MTMaMe-Merge_02012025163610-gemma-2-9B-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | Artples/L-MChat-7b | Artples/L-MChat-7b | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-02 |  | mradermacher/L-MChat-7b-i1-GGUF,mradermacher/L-MChat-7b-GGUF,tensorblock/L-MChat |  |
| open_llm_leaderboard_v2 | zelk12/T31122024203920-gemma-2-9B | zelk12/T31122024203920-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-31 |  | zelk12/T31122024203920-gemma-2-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | zelk12/gemma-2-S2MTM-9B | zelk12/gemma-2-S2MTM-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-11 |  | zelk12/gemma-2-S2MTM-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | 0-hero/Matter-0.2-7B-DPO | 0-hero/Matter-0.2-7B-DPO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-13 |  | mradermacher/Matter-0.2-7B-DPO-GGUF,QuantFactory/Matter-0.2-7B-DPO-GGUF |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-jpn-it-abliterated-17-ORPO | ymcki/gemma-2-2b-jpn-it-abliterated-17-ORPO | hf_id | text-generation | 2.614 | gemma | 2024-10-18 |  | mradermacher/gemma-2-2b-jpn-it-abliterated-17-ORPO-i1-GGUF,mradermacher/gemma-2- |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-jpn-it-abliterated-18 | ymcki/gemma-2-2b-jpn-it-abliterated-18 | hf_id | text-generation | 2.614 | gemma | 2024-10-15 |  | mradermacher/gemma-2-2b-jpn-it-abliterated-18-i1-GGUF,mradermacher/gemma-2-2b-jp |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-jpn-it-abliterated-18-ORPO | ymcki/gemma-2-2b-jpn-it-abliterated-18-ORPO | hf_id | text-generation | 2.614 | gemma | 2024-10-22 |  | mradermacher/gemma-2-2b-jpn-it-abliterated-18-ORPO-i1-GGUF,mradermacher/gemma-2- |  |
| open_llm_leaderboard_v2 | ymcki/gemma-2-2b-jpn-it-abliterated-24 | ymcki/gemma-2-2b-jpn-it-abliterated-24 | hf_id | text-generation | 2.614 | gemma | 2024-10-24 |  | mradermacher/gemma-2-2b-jpn-it-abliterated-24-i1-GGUF,mradermacher/gemma-2-2b-jp |  |
| open_llm_leaderboard_v2 | yuvraj17/Llama3-8B-SuperNova-Spectrum-Hermes-DPO | yuvraj17/Llama3-8B-SuperNova-Spectrum-Hermes-DPO | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-24 |  | mradermacher/Llama3-8B-SuperNova-Spectrum-Hermes-DPO-i1-GGUF,mradermacher/Llama3 |  |
| open_llm_leaderboard_v2 | AI-MO/NuminaMath-7B-CoT | project-numina/NuminaMath-7B-CoT | hf_id | text-generation | 6.91 | apache-2.0 | 2024-07-15 |  |  |  |
| open_llm_leaderboard_v2 | Aashraf995/Creative-7B-nerd | Aashraf995/Creative-7B-nerd | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-13 |  | mradermacher/Creative-7B-nerd-GGUF,mradermacher/Creative-7B-nerd-i1-GGUF |  |
| open_llm_leaderboard_v2 | Aashraf995/Qwen-Evo-7B | Aashraf995/Qwen-Evo-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-13 |  | mradermacher/Qwen-Evo-7B-i1-GGUF,mradermacher/Qwen-Evo-7B-GGUF |  |
| open_llm_leaderboard_v2 | Alepach/notHumpback-M1 | Alepach/Llama-notHumpback-M1-3B | hf_id | text-generation | 3.213 | llama3.2 | 2024-12-31 |  | mradermacher/notHumpback-M1-3b-GGUF |  |
| open_llm_leaderboard_v2 | ArliAI/Llama-3.1-8B-ArliAI-RPMax-v1.1 | ArliAI/Llama-3.1-8B-ArliAI-RPMax-v1.1 | hf_id | text-generation | 8.03 | llama3 | 2024-08-23 |  | bartowski/Llama-3.1-8B-ArliAI-RPMax-v1.1-GGUF,backyardai/Llama-3.1-8B-ArliAI-RPM |  |
| open_llm_leaderboard_v2 | tensoropera/Fox-1-1.6B | tensoropera/Fox-1-1.6B | hf_id | text-generation | 1.665 | apache-2.0 | 2024-06-13 |  | mradermacher/Fox-1-1.6B-GGUF,QuantFactory/Fox-1-1.6B-GGUF,tensorblock/Fox-1-1.6B |  |
| open_llm_leaderboard_v2 | tensopolis/qwen2.5-7b-tensopolis-v1 | tensopolis/qwen2.5-7b-tensopolis-v1 | hf_id |  | 7.616 | apache-2.0 | 2025-02-24 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/qwen2.5-7b-tensopolis-v2 | tensopolis/qwen2.5-7b-tensopolis-v2 | hf_id |  | 7.616 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | theo77186/Qwen2.5-Coder-7B-Instruct-20241106 | theo77186/Qwen2.5-Coder-7B-Instruct-20241106 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-08 |  | MaziyarPanahi/Qwen2.5-Coder-7B-Instruct-20241106-GGUF |  |
| open_llm_leaderboard_v2 | theprint/CleverBoi-7B-v2 | theprint/CleverBoi-7B-v2 | hf_id | text-generation | 7.0 | apache-2.0 | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | theprint/CleverBoi-Llama-3.1-8B-Instruct | theprint/CleverBoi-Llama-3.1-8B-Instruct | hf_id | text-generation | 8.0 | apache-2.0 | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | theprint/Code-Llama-Bagel-8B | theprint/Code-Llama-Bagel-8B | hf_id |  | 8.03 | llama3 | 2024-06-21 |  |  |  |
| open_llm_leaderboard_v2 | theprint/Conversely-Mistral-7B | theprint/Conversely-Mistral-7B | hf_id | text-generation | 7.0 | apache-2.0 | 2024-12-05 |  |  |  |
| open_llm_leaderboard_v2 | theprint/Llama-3.2-3B-VanRossum | theprint/Llama-3.2-3B-VanRossum | hf_id |  | 3.213 | apache-2.0 | 2024-11-14 |  |  |  |
| open_llm_leaderboard_v2 | sumink/llamaft | sumink/llamaft | hf_id |  | 3.213 |  | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | sumink/llftfl7 | sumink/llftfl7 | hf_id |  | 3.213 |  | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | sumink/somerft | sumink/somerft | hf_id |  | 1.543 |  | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | sunbaby/BrainCog-8B-0.1-Instruct | BAAI/Brainmu-SpikeCamera | hf_id |  | 0.0 | apache-2.0 | 2024-07-31 |  |  |  |
| open_llm_leaderboard_v2 | tangledgroup/tangled-llama-pints-1.5b-v0.1-instruct | tangledlabs/tangled-llama-pints-1.5b-v0.1-instruct | hf_id |  | 1.5 | apache-2.0 | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | tangledgroup/tangled-llama-pints-1.5b-v0.2-instruct | tangledlabs/tangled-llama-pints-1.5b-v0.2-instruct | hf_id |  | 1.5 | apache-2.0 | 2024-09-14 |  |  |  |
| open_llm_leaderboard_v2 | tanliboy/lambda-gemma-2-9b-dpo | tanliboy/lambda-gemma-2-9b-dpo | hf_id | text-generation | 9.242 | gemma | 2024-07-24 |  |  |  |
| open_llm_leaderboard_v2 | theprint/ReWiz-7B | theprint/ReWiz-7B | hf_id | text-generation | 7.248 | apache-2.0 | 2024-10-08 |  | mradermacher/ReWiz-7B-i1-GGUF,mradermacher/ReWiz-7B-GGUF |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-bgem3 | tinycompany/SigmaBoi-bge-m3 | hf_id | text-generation | 2.943 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/BiBo-v0.7 | tinycompany/BiBo-v0.7 | hf_id | text-generation | 2.943 | mit | 2025-03-12 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/ShawtyIsBad-bgem3 | tinycompany/ShawtyIsBad-bgem3 | hf_id | text-generation | 1.436 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/ShawtyIsBad-e5-large | tinycompany/ShawtyIsBad-e5-large | hf_id | text-generation | 1.436 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/ShawtyIsBad-ib | tinycompany/ShawtyIsBad-ib | hf_id | text-generation | 1.436 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/ShawtyIsBad-nomic-moe | tinycompany/ShawtyIsBad-nomic-moe | hf_id | text-generation | 1.436 | mit | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/ShawtyIsBad-nomic1.5 | tinycompany/ShawtyIsBad-nomic1.5 | hf_id | text-generation | 1.436 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-base | tinycompany/SigmaBoi-base | hf_id | text-generation | 2.943 | mit | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-bge-m3 | tinycompany/SigmaBoi-bge-m3 | hf_id | text-generation | 2.943 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-ib | tinycompany/SigmaBoi-ib | hf_id | text-generation | 2.943 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-nomic-moe | tinycompany/SigmaBoi-nomic-moe-bf16 | hf_id | text-generation | 2.943 | mit | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-nomic1.5 | tinycompany/SigmaBoi-nomic1.5 | hf_id | text-generation | 2.943 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/SigmaBoi-nomic1.5-fp32 | tinycompany/SigmaBoi-nomic1.5-fp32 | hf_id | text-generation | 2.943 | mit | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tinycompany/Tamed-Shawty | tinycompany/Tamed-Shawty | hf_id | text-generation | 1.562 | mit | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Gutenberg-Doppel-7B-FFT | nbeerbower/Mistral-Gutenberg-Doppel-7B-FFT | hf_id | text-generation | 7.242 | apache-2.0 | 2024-11-18 |  | mradermacher/Mistral-Gutenberg-Doppel-7B-FFT-GGUF,mradermacher/Mistral-Gutenberg |  |
| open_llm_leaderboard_v2 | nbeerbower/gemma2-gutenberg-9B | nbeerbower/gemma2-gutenberg-9B | hf_id | text-generation | 9.242 | gemma | 2024-07-14 |  | mradermacher/gemma2-gutenberg-9B-i1-GGUF,mradermacher/gemma2-gutenberg-9B-GGUF,b |  |
| open_llm_leaderboard_v2 | nbeerbower/llama-3-gutenberg-8B | nbeerbower/llama-3-gutenberg-8B | hf_id | text-generation | 8.03 | other | 2024-05-05 |  | mradermacher/llama-3-gutenberg-8B-GGUF,featherless-ai-quants/nbeerbower-llama-3- |  |
| open_llm_leaderboard_v2 | nbeerbower/Dumpling-Qwen2.5-7B-1k-r16 | nbeerbower/Dumpling-Qwen2.5-7B-1k-r16 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-31 |  | mradermacher/Dumpling-Qwen2.5-7B-1k-r16-i1-GGUF,mradermacher/Dumpling-Qwen2.5-7B |  |
| open_llm_leaderboard_v2 | mukaj/Llama-3.1-Hawkish-8B | mukaj/Llama-3.1-Hawkish-8B | hf_id | text-generation | 8.03 | other | 2024-10-26 |  | bartowski/Llama-3.1-Hawkish-8B-GGUF,mradermacher/Llama-3.1-Hawkish-8B-i1-GGUF,De |  |
| open_llm_leaderboard_v2 | natong19/Qwen2-7B-Instruct-abliterated | natong19/Qwen2-7B-Instruct-abliterated | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-14 |  | cgus/Qwen2-7B-Instruct-abliterated-iMat-GGUF,Dabitron/Qwen2-7B-Instruct-ablitera |  |
| open_llm_leaderboard_v2 | nbeerbower/Dumpling-Qwen2.5-1.5B | nbeerbower/Dumpling-Qwen2.5-1.5B | hf_id | text-generation | 1.544 | apache-2.0 | 2025-01-29 |  | mradermacher/Dumpling-Qwen2.5-1.5B-i1-GGUF,mradermacher/Dumpling-Qwen2.5-1.5B-GG |  |
| open_llm_leaderboard_v2 | nbeerbower/llama3.1-cc-8B | nbeerbower/llama3.1-cc-8B | hf_id | text-generation | 8.03 | llama3 | 2024-08-18 |  | mradermacher/llama3.1-cc-8B-i1-GGUF,mradermacher/llama3.1-cc-8B-GGUF,jott1970/ll |  |
| open_llm_leaderboard_v2 | nbeerbower/Dumpling-Qwen2.5-7B-1k-r64-2e-5 | nbeerbower/Dumpling-Qwen2.5-7B-1k-r64-2e-5 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-02 |  | mradermacher/Dumpling-Qwen2.5-7B-1k-r64-2e-5-i1-GGUF,mradermacher/Dumpling-Qwen2 |  |
| open_llm_leaderboard_v2 | nbeerbower/EVA-abliterated-TIES-Qwen2.5-1.5B | nbeerbower/EVA-abliterated-TIES-Qwen2.5-1.5B | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-29 |  | mradermacher/EVA-abliterated-TIES-Qwen2.5-1.5B-i1-GGUF,mradermacher/EVA-ablitera |  |
| open_llm_leaderboard_v2 | nbeerbower/Gemma2-Gutenberg-Doppel-9B | nbeerbower/Gemma2-Gutenberg-Doppel-9B | hf_id | text-generation | 9.242 | gemma | 2024-09-29 |  | bartowski/Gemma2-Gutenberg-Doppel-9B-GGUF |  |
| open_llm_leaderboard_v2 | nbeerbower/Hermes2-Gutenberg2-Mistral-7B | nbeerbower/Hermes2-Gutenberg2-Mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-09-30 |  | MaziyarPanahi/Hermes2-Gutenberg2-Mistral-7B-GGUF,mradermacher/Hermes2-Gutenberg2 |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.4-falcon3-7b-instruct | neopolita/jessi-v0.4-falcon3-7b-instruct | hf_id |  | 7.456 | other | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.5-falcon3-7b-instruct | neopolita/jessi-v0.5-falcon3-7b-instruct | hf_id |  | 7.456 | other | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.6-falcon3-7b-instruct | neopolita/jessi-v0.6-falcon3-7b-instruct | hf_id |  | 7.456 | other | 2025-01-20 |  |  |  |
| open_llm_leaderboard_v2 | newsbang/Homer-7B-v0.1 | newsbang/Homer-7B-v0.1 | hf_id |  | 7.616 | apache-2.0 | 2024-11-14 |  |  |  |
| open_llm_leaderboard_v2 | newsbang/Homer-v1.0-Qwen2.5-7B | newsbang/Homer-v1.0-Qwen2.5-7B | hf_id |  | 7.616 | apache-2.0 | 2024-12-04 |  |  |  |
| open_llm_leaderboard_v2 | nguyentd/FinancialAdvice-Qwen2.5-7B | nguyentd/FinancialAdvice-Qwen2.5-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-21 |  | nguyentd/FinancialAdvice-Qwen2.5-7B.gguf,mradermacher/FinancialAdvice-Qwen2.5-7B |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.3-falcon3-7b-instruct | neopolita/jessi-v0.3-falcon3-7b-instruct | hf_id |  | 7.456 | other | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | nhyha/N3N_Llama-3.1-8B-Instruct_1028_0216 | nhyha/N3N_Llama-3.1-8B-Instruct_1028_0216 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | nhyha/merge_Qwen2.5-7B-Instruct_20241023_0314 | nhyha/N3N_Qwen2.5-7B-Instruct_20241023_0314 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-23 |  | mradermacher/N3N_Qwen2.5-7B-Instruct_20241023_0314-GGUF |  |
| open_llm_leaderboard_v2 | nbrahme/IndusQ | nbrahme/IndusQ | hf_id |  | 1.176 | osl-3.0 | 2024-09-16 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.1-qwen2.5-7b-instruct | neopolita/jessi-v0.1-qwen2.5-7b-instruct | hf_id |  | 7.616 | apache-2.0 | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.2-falcon3-7b-instruct | neopolita/jessi-v0.2-falcon3-7b-instruct | hf_id |  | 7.456 | other | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Tess-3-7B-SFT | migtissera/Tess-3-7B-SFT | hf_id | text-generation | 7.248 | apache-2.0 | 2024-07-09 |  | mradermacher/Tess-3-7B-SFT-i1-GGUF,bartowski/Tess-3-7B-SFT-GGUF,mradermacher/Tes |  |
| open_llm_leaderboard_v2 | meetkai/functionary-small-v3.1 | meetkai/functionary-small-v3.1 | hf_id | text-generation | 8.03 | mit | 2024-07-26 |  | mradermacher/functionary-small-v3.1-i1-GGUF,bartowski/functionary-small-v3.1-GGU |  |
| open_llm_leaderboard_v2 | mhl1/Qwen2.5-0.5B-cinstruct-stage1 | mhl1/Qwen2.5-0.5B-cinstruct-stage1 | hf_id |  | 0.63 | apache-2.0 | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | microsoft/Orca-2-7b | microsoft/Orca-2-7b | hf_id | text-generation | 7.0 | other | 2023-11-14 |  | TheBloke/Orca-2-7B-GGUF,mradermacher/Orca-2-7b-i1-GGUF,mradermacher/Orca-2-7b-GG |  |
| open_llm_leaderboard_v2 | mobiuslabsgmbh/DeepSeek-R1-ReDistill-Qwen-7B-v1.1 | mobiuslabsgmbh/DeepSeek-R1-ReDistill-Qwen-7B-v1.1 | hf_id | text-generation | 7.616 | mit | 2025-01-27 |  | mradermacher/DeepSeek-R1-ReDistill-Qwen-7B-v1.1-i1-GGUF,mradermacher/DeepSeek-R1 |  |
| open_llm_leaderboard_v2 | mlabonne/Daredevil-8B | mlabonne/Daredevil-8B | hf_id | text-generation | 8.03 | other | 2024-05-25 |  | mradermacher/Daredevil-8B-GGUF,QuantFactory/Daredevil-8B-GGUF,featherless-ai-qua |  |
| open_llm_leaderboard_v2 | mobiuslabsgmbh/DeepSeek-R1-ReDistill-Llama3-8B-v1.1 | mobiuslabsgmbh/DeepSeek-R1-ReDistill-Llama3-8B-v1.1 | hf_id | text-generation | 8.03 | mit | 2025-01-29 |  | mradermacher/DeepSeek-R1-ReDistill-Llama3-8B-v1.1-i1-GGUF,mradermacher/DeepSeek- |  |
| open_llm_leaderboard_v2 | monsterapi/Llama-3_1-8B-Instruct-orca-ORPO | monsterapi/Llama-3_1-8B-Instruct-orca-ORPO | hf_id |  | 8.0 | apache-2.0 | 2024-08-01 |  |  |  |
| open_llm_leaderboard_v2 | mosama/Qwen2.5-1.5B-Instruct-CoT-Reflection | mosama/Qwen2.5-1.5B-Instruct-CoT-Reflection | hf_id | text-generation | 1.544 | apache-2.0 | 2024-12-22 |  | mradermacher/Qwen2.5-1.5B-Instruct-CoT-Reflection-GGUF |  |
| open_llm_leaderboard_v2 | mistralai/Ministral-8B-Instruct-2410 | mistralai/Ministral-8B-Instruct-2410 | hf_id |  | 8.02 | other | 2024-10-15 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-7B-v0.3 | mistralai/Mistral-7B-v0.3 | hf_id |  | 7.248 | apache-2.0 | 2024-05-22 |  |  |  |
| open_llm_leaderboard_v2 | mkurman/llama-3.2-MEDIT-3B-o1 | mkurman/llama-3.2-MEDIT-3B-o1 | hf_id | text-generation | 3.607 | llama3.2 | 2025-01-03 |  | mradermacher/llama-3.2-MEDIT-3B-o1-i1-GGUF,mradermacher/llama-3.2-MEDIT-3B-o1-GG |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-SimPO | princeton-nlp/Llama-3-Instruct-8B-SimPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | legraphista/Llama-3-Instruct-8B-SimPO-IMat-GGUF,mradermacher/Llama-3-Instruct-8B |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-KTO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-KTO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-KTO-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-ORPO | princeton-nlp/Llama-3-Instruct-8B-ORPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Instruct-8B-ORPO-GGUF,featherless-ai-quants/princeton-nlp-Ll |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-ORPO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-ORPO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-ORPO-v0.2-GGUF,featherless-ai-quants/princeton-n |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-RDPO | princeton-nlp/Llama-3-Instruct-8B-RDPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | QuantFactory/Llama-3-Instruct-8B-RDPO-GGUF,featherless-ai-quants/princeton-nlp-L |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-RDPO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-RDPO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-RDPO-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-RRHF | princeton-nlp/Llama-3-Instruct-8B-RRHF | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | featherless-ai-quants/princeton-nlp-Llama-3-Instruct-8B-RRHF-GGUF,tensorblock/Ll |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-RRHF-v0.2 | princeton-nlp/Llama-3-Instruct-8B-RRHF-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-RRHF-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-SLiC-HF | princeton-nlp/Llama-3-Instruct-8B-SLiC-HF | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-SLiC-HF-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-SLiC-HF-v0.2 | princeton-nlp/Llama-3-Instruct-8B-SLiC-HF-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-SLiC-HF-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-KTO | princeton-nlp/Llama-3-Instruct-8B-KTO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Instruct-8B-KTO-GGUF,featherless-ai-quants/princeton-nlp-Lla |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-SimPO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-SimPO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | matrixportalx/Llama-3-Instruct-8B-SimPO-v0.2-Q4_K_M-GGUF,matrixportalx/Llama-3-I |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-CPO | princeton-nlp/Mistral-7B-Base-SFT-CPO | hf_id | text-generation | 7.242 |  | 2024-07-06 |  | tensorblock/Mistral-7B-Base-SFT-CPO-GGUF,DevQuasar-6/princeton-nlp.Mistral-7B-Ba |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-DPO | princeton-nlp/Mistral-7B-Base-SFT-DPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Base-SFT-DPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-IPO | princeton-nlp/Mistral-7B-Base-SFT-IPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Base-SFT-IPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-KTO | princeton-nlp/Mistral-7B-Base-SFT-KTO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Base-SFT-KTO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-RDPO | princeton-nlp/Mistral-7B-Base-SFT-RDPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | QuantFactory/Mistral-7B-Base-SFT-RDPO-GGUF,tensorblock/Mistral-7B-Base-SFT-RDPO- |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-RRHF | princeton-nlp/Mistral-7B-Base-SFT-RRHF | hf_id | text-generation | 7.242 |  | 2024-07-06 |  |  |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-SLiC-HF | princeton-nlp/Mistral-7B-Base-SFT-SLiC-HF | hf_id | text-generation | 7.242 |  | 2024-07-06 |  | tensorblock/Mistral-7B-Base-SFT-SLiC-HF-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-KTO | princeton-nlp/Llama-3-Base-8B-SFT-KTO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Base-8B-SFT-KTO-GGUF |  |
| open_llm_leaderboard_v2 | prince-canuma/Ministral-8B-Instruct-2410-HF | prince-canuma/Ministral-8B-Instruct-2410-HF | hf_id |  | 8.02 | other | 2024-10-16 |  |  |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-8B-ProLong-512k-Base | princeton-nlp/Llama-3-8B-ProLong-512k-Base | hf_id |  | 8.03 | llama3 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-8B-ProLong-512k-Instruct | princeton-nlp/Llama-3-8B-ProLong-512k-Instruct | hf_id |  | 8.03 | llama3 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-8B-ProLong-64k-Base | princeton-nlp/Llama-3-8B-ProLong-64k-Base | hf_id | text-generation | 8.03 | llama3 | 2024-07-22 |  | mradermacher/Llama-3-8B-ProLong-64k-Base-i1-GGUF,mradermacher/Llama-3-8B-ProLong |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT | princeton-nlp/Llama-3-Base-8B-SFT | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Base-8B-SFT-GGUF,featherless-ai-quants/princeton-nlp-Llama-3 |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-CPO | princeton-nlp/Llama-3-Base-8B-SFT-CPO | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Base-8B-SFT-CPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-DPO | princeton-nlp/Llama-3-Base-8B-SFT-DPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Base-8B-SFT-DPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-IPO | princeton-nlp/Llama-3-Base-8B-SFT-IPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | featherless-ai-quants/princeton-nlp-Llama-3-Base-8B-SFT-IPO-GGUF,tensorblock/Lla |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Base-SFT-SimPO | princeton-nlp/Mistral-7B-Base-SFT-SimPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | QuantFactory/Mistral-7B-Base-SFT-SimPO-GGUF,featherless-ai-quants/princeton-nlp- |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-ORPO | princeton-nlp/Llama-3-Base-8B-SFT-ORPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Base-8B-SFT-ORPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-RDPO | princeton-nlp/Llama-3-Base-8B-SFT-RDPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | tensorblock/Llama-3-Base-8B-SFT-RDPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-RRHF | princeton-nlp/Llama-3-Base-8B-SFT-RRHF | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | featherless-ai-quants/princeton-nlp-Llama-3-Base-8B-SFT-RRHF-GGUF,tensorblock/Ll |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Base-8B-SFT-SLiC-HF | princeton-nlp/Llama-3-Base-8B-SFT-SLiC-HF | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Base-8B-SFT-SLiC-HF-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-CPO | princeton-nlp/Llama-3-Instruct-8B-CPO | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-CPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-CPO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-CPO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-CPO-v0.2-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-DPO | princeton-nlp/Llama-3-Instruct-8B-DPO | hf_id | text-generation | 8.03 |  | 2024-05-17 |  | QuantFactory/Llama-3-Instruct-8B-DPO-GGUF,tensorblock/Llama-3-Instruct-8B-DPO-GG |  |
| open_llm_leaderboard_v2 | princeton-nlp/Llama-3-Instruct-8B-DPO-v0.2 | princeton-nlp/Llama-3-Instruct-8B-DPO-v0.2 | hf_id | text-generation | 8.03 |  | 2024-07-06 |  | tensorblock/Llama-3-Instruct-8B-DPO-v0.2-GGUF,featherless-ai-quants/princeton-nl |  |
| open_llm_leaderboard_v2 | princeton-nlp/Sheared-LLaMA-1.3B | princeton-nlp/Sheared-LLaMA-1.3B | hf_id | text-generation | 1.3 | apache-2.0 | 2023-10-10 |  | tensorblock/Sheared-LLaMA-1.3B-GGUF,Aloshe/Sheared-LLaMA-1.3B-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-CPO | princeton-nlp/Mistral-7B-Instruct-CPO | hf_id | text-generation | 7.242 |  | 2024-07-06 |  | tensorblock/Mistral-7B-Instruct-CPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-DPO | princeton-nlp/Mistral-7B-Instruct-DPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | QuantFactory/Mistral-7B-Instruct-DPO-GGUF,tensorblock/Mistral-7B-Instruct-DPO-GG |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-IPO | princeton-nlp/Mistral-7B-Instruct-IPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Instruct-IPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-KTO | princeton-nlp/Mistral-7B-Instruct-KTO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Instruct-KTO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-ORPO | princeton-nlp/Mistral-7B-Instruct-ORPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | tensorblock/Mistral-7B-Instruct-ORPO-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-RDPO | princeton-nlp/Mistral-7B-Instruct-RDPO | hf_id | text-generation | 7.242 |  | 2024-05-17 |  | QuantFactory/Mistral-7B-Instruct-RDPO-GGUF,tensorblock/Mistral-7B-Instruct-RDPO- |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-RRHF | princeton-nlp/Mistral-7B-Instruct-RRHF | hf_id | text-generation | 7.242 |  | 2024-07-06 |  | tensorblock/Mistral-7B-Instruct-RRHF-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Mistral-7B-Instruct-SLiC-HF | princeton-nlp/Mistral-7B-Instruct-SLiC-HF | hf_id | text-generation | 7.242 |  | 2024-07-06 |  | tensorblock/Mistral-7B-Instruct-SLiC-HF-GGUF |  |
| open_llm_leaderboard_v2 | postbot/gpt2-medium-emailgen | postbot/gpt2-medium-emailgen | hf_id | text-generation | 0.38 | apache-2.0 | 2022-09-29 |  | mradermacher/gpt2-medium-emailgen-i1-GGUF,mradermacher/gpt2-medium-emailgen-GGUF |  |
| open_llm_leaderboard_v2 | princeton-nlp/Sheared-LLaMA-2.7B | princeton-nlp/Sheared-LLaMA-2.7B | hf_id | text-generation | 2.7 | apache-2.0 | 2023-10-10 |  | paul-stansifer/qw-shearedllama-4e-5x2-3b-gguf |  |
| open_llm_leaderboard_v2 | princeton-nlp/gemma-2-9b-it-SimPO | princeton-nlp/gemma-2-9b-it-SimPO | hf_id | text-generation | 9.242 | mit | 2024-07-16 |  | mradermacher/gemma-2-9b-it-SimPO-i1-GGUF,mradermacher/gemma-2-9b-it-SimPO-GGUF,Q |  |
| open_llm_leaderboard_v2 | prithivMLmods/Bellatrix-1.5B-xElite | prithivMLmods/Bellatrix-1.5B-xElite | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-25 |  | mradermacher/Bellatrix-1.5B-xElite-i1-GGUF,mradermacher/Bellatrix-1.5B-xElite-GG |  |
| open_llm_leaderboard_v2 | prithivMLmods/Bellatrix-Tiny-1.5B-R1 | prithivMLmods/Bellatrix-Tiny-1.5B-R1 | hf_id | text-generation | 1.544 | apache-2.0 | 2025-01-31 |  | mradermacher/Bellatrix-Tiny-1.5B-R1-i1-GGUF,mradermacher/Bellatrix-Tiny-1.5B-R1- |  |
| open_llm_leaderboard_v2 | prithivMLmods/Bellatrix-Tiny-1B-v2 | prithivMLmods/Bellatrix-Tiny-1B-v2 | hf_id | text-generation | 1.236 | llama3.2 | 2025-01-26 |  | mradermacher/Bellatrix-Tiny-1B-v2-i1-GGUF,mradermacher/Bellatrix-Tiny-1B-v2-GGUF |  |
| open_llm_leaderboard_v2 | oopere/Llama-FinSent-S | oopere/Llama-FinSent-S | hf_id | text-generation | 0.914 | llama3.2 | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned40-llama-3.2-1B | oopere/Llama-3.2-1B-pruned-40pct | hf_id | text-generation | 0.914 | llama3.2 | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | openbmb/MiniCPM-S-1B-sft-llama-format | openbmb/MiniCPM-S-1B-sft-llama-format | hf_id | text-generation | 1.0 | apache-2.0 | 2024-06-14 |  | mradermacher/MiniCPM-S-1B-sft-llama-format-GGUF |  |
| open_llm_leaderboard_v2 | nvidia/Mistral-NeMo-Minitron-8B-Base | nvidia/Mistral-NeMo-Minitron-8B-Base | hf_id | text-generation | 8.414 | other | 2024-08-19 |  | legraphista/Mistral-NeMo-Minitron-8B-Base-IMat-GGUF,QuantFactory/Mistral-NeMo-Mi |  |
| open_llm_leaderboard_v2 | openchat/openchat-3.5-1210 | openchat/openchat-3.5-1210 | hf_id | text-generation | 7.242 | apache-2.0 | 2023-12-12 |  | TheBloke/openchat-3.5-1210-GGUF,mradermacher/openchat-3.5-1210-i1-GGUF,second-st |  |
| open_llm_leaderboard_v2 | nlpguy/StarFusion-alpha1 | nlpguy/StarFusion-alpha1 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-13 |  | mradermacher/StarFusion-alpha1-GGUF,Stark2008/StarFusion-alpha1-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | nothingiisreal/L3.1-8B-Celeste-V1.5 | nothingiisreal/L3.1-8B-Celeste-V1.5 | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-27 |  | bartowski/L3.1-8B-Celeste-V1.5-GGUF,mradermacher/L3.1-8B-Celeste-V1.5-GGUF,mrade |  |
| open_llm_leaderboard_v2 | nvidia/AceInstruct-7B | nvidia/AceInstruct-7B | hf_id | text-generation | 7.616 | cc-by-nc-4.0 | 2025-01-15 |  | bartowski/nvidia_AceInstruct-7B-GGUF,mradermacher/AceInstruct-7B-i1-GGUF,mraderm |  |
| open_llm_leaderboard_v2 | nvidia/AceMath-7B-Instruct | nvidia/AceMath-7B-Instruct | hf_id | text-generation | 7.616 | cc-by-nc-4.0 | 2025-01-13 |  | mradermacher/AceMath-7B-Instruct-i1-GGUF,mradermacher/AceMath-7B-Instruct-GGUF,D |  |
| open_llm_leaderboard_v2 | nvidia/AceMath-7B-RM | nvidia/AceMath-7B-RM | hf_id | text-generation | 7.071 | cc-by-nc-4.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/Hymba-1.5B-Instruct | nvidia/Hymba-1.5B-Instruct | hf_id | text-generation | 1.523 | other | 2024-10-31 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/Minitron-4B-Base | nvidia/Minitron-4B-Base | hf_id | text-generation | 4.0 | other | 2024-07-19 |  | legraphista/Minitron-4B-Base-GGUF,mradermacher/Minitron-4B-Base-i1-GGUF,QuantFac |  |
| open_llm_leaderboard_v2 | nvidia/Minitron-8B-Base | nvidia/Minitron-8B-Base | hf_id | text-generation | 8.0 | other | 2024-07-19 |  | legraphista/Minitron-8B-Base-GGUF,DevQuasar-7/nvidia.Minitron-8B-Base-GGUF,tenso |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_6_3B-Instruct | pankajmathur/orca_mini_v9_6_3B-Instruct | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-03 |  | mradermacher/orca_mini_v9_6_3B-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_0_3B-Instruct | pankajmathur/orca_mini_v9_0_3B-Instruct | hf_id | text-generation | 3.213 | llama3.2 | 2024-12-27 |  | mradermacher/orca_mini_v9_0_3B-Instruct-i1-GGUF,mradermacher/orca_mini_v9_0_3B-I |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_1_1B-Instruct | pankajmathur/orca_mini_v9_1_1B-Instruct | hf_id | text-generation | 1.236 | llama3.2 | 2024-12-27 |  | mradermacher/orca_mini_v9_1_1B-Instruct-i1-GGUF,mradermacher/orca_mini_v9_1_1B-I |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_5_1B-Instruct | pankajmathur/orca_mini_v9_5_1B-Instruct | hf_id | text-generation | 1.236 | llama3.2 | 2025-01-02 |  | mradermacher/orca_mini_v9_5_1B-Instruct-i1-GGUF,mradermacher/orca_mini_v9_5_1B-I |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_5_1B-Instruct_preview | pankajmathur/orca_mini_v9_5_1B-Instruct_preview | hf_id | text-generation | 1.236 | llama3.2 | 2024-12-30 |  | mradermacher/orca_mini_v9_5_1B-Instruct_preview-i1-GGUF,mradermacher/orca_mini_v |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_5_3B-Instruct | pankajmathur/orca_mini_v9_5_3B-Instruct | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-01 |  | mradermacher/orca_mini_v9_5_3B-Instruct-GGUF,mradermacher/orca_mini_v9_5_3B-Inst |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_6_1B-Instruct | pankajmathur/orca_mini_v9_6_1B-Instruct | hf_id | text-generation | 1.236 | llama3.2 | 2025-01-06 |  | mradermacher/orca_mini_v9_6_1B-Instruct-i1-GGUF,mradermacher/orca_mini_v9_6_1B-I |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_7_1B-Instruct | pankajmathur/orca_mini_v9_7_1B-Instruct | hf_id | text-generation | 1.236 | llama3.2 | 2025-01-04 |  | mradermacher/orca_mini_v9_7_1B-Instruct-GGUF,mradermacher/orca_mini_v9_7_1B-Inst |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_7_3B-Instruct | pankajmathur/orca_mini_v9_7_3B-Instruct | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-05 |  | mradermacher/orca_mini_v9_7_3B-Instruct-i1-GGUF,mradermacher/orca_mini_v9_7_3B-I |  |
| open_llm_leaderboard_v2 | pints-ai/1.5-Pints-16K-v0.1 | pints-ai/1.5-Pints-16K-v0.1 | hf_id | text-generation | 1.566 | mit | 2024-08-07 |  | mradermacher/1.5-Pints-16K-v0.1-i1-GGUF,mradermacher/1.5-Pints-16K-v0.1-GGUF,Fel |  |
| open_llm_leaderboard_v2 | pints-ai/1.5-Pints-2K-v0.1 | pints-ai/1.5-Pints-2K-v0.1 | hf_id | text-generation | 1.566 | mit | 2024-08-07 |  | mradermacher/1.5-Pints-2K-v0.1-i1-GGUF,mradermacher/1.5-Pints-2K-v0.1-GGUF,Fella |  |
| open_llm_leaderboard_v2 | piotr25691/thea-3b-25r | lunahr/thea-3b-25r | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-11 |  | mradermacher/thea-3b-25r-i1-GGUF,mradermacher/thea-3b-25r-GGUF |  |
| open_llm_leaderboard_v2 | piotr25691/thea-c-3b-25r | lunahr/thea-c-3b-25r | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-14 |  | mradermacher/thea-c-3b-25r-i1-GGUF,mradermacher/thea-c-3b-25r-GGUF |  |
| open_llm_leaderboard_v2 | piotr25691/thea-rp-3b-25r | lunahr/thea-rp-3b-25r | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-13 |  | mradermacher/thea-rp-3b-25r-i1-GGUF,mradermacher/thea-rp-3b-25r-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/Al_Dente_v1_8b | pankajmathur/Al_Dente_v1_8b | hf_id | text-generation | 8.03 | llama3 | 2024-06-02 |  | mradermacher/Al_Dente_v1_8b-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_3b | pankajmathur/orca_mini_3b | hf_id | text-generation | 3.426 | cc-by-nc-sa-4.0 | 2023-06-22 |  | mradermacher/orca_mini_3b-i1-GGUF,mradermacher/orca_mini_3b-GGUF,tensorblock/orc |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_7b | pankajmathur/orca_mini_7b | hf_id | text-generation | 6.738 | cc-by-nc-sa-4.0 | 2023-06-23 |  | mradermacher/orca_mini_7b-GGUF,mradermacher/orca_mini_7b-i1-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v2_7b | pankajmathur/orca_mini_v2_7b | hf_id | text-generation | 6.738 | cc-by-nc-sa-4.0 | 2023-07-03 |  | mradermacher/orca_mini_v2_7b-i1-GGUF,mradermacher/orca_mini_v2_7b-GGUF |  |
| open_llm_leaderboard_v2 | yuvraj17/Llama3-8B-abliterated-Spectrum-slerp | yuvraj17/Llama3-8B-abliterated-Spectrum-slerp | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-22 |  | mradermacher/Llama3-8B-abliterated-Spectrum-slerp-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v3_7b | pankajmathur/orca_mini_v3_7b | hf_id | text-generation | 6.738 | other | 2023-08-07 |  | TheBloke/orca_mini_v3_7B-GGUF,mradermacher/orca_mini_v3_7b-i1-GGUF,mradermacher/ |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v5_8b | pankajmathur/orca_mini_v5_8b | hf_id | text-generation | 8.03 | llama3 | 2024-05-26 |  | mradermacher/orca_mini_v5_8b-i1-GGUF,mradermacher/orca_mini_v5_8b-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v5_8b_dpo | pankajmathur/orca_mini_v5_8b_dpo | hf_id | text-generation | 8.03 | llama3 | 2024-05-30 |  | mradermacher/orca_mini_v5_8b_dpo-GGUF,mradermacher/orca_mini_v5_8b_dpo-i1-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v5_8b_orpo | pankajmathur/orca_mini_v5_8b_orpo | hf_id | text-generation | 8.03 | llama3 | 2024-05-31 |  | mradermacher/orca_mini_v5_8b_orpo-i1-GGUF,mradermacher/orca_mini_v5_8b_orpo-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v6_8b | pankajmathur/orca_mini_v6_8b | hf_id | text-generation | 8.03 | llama3 | 2024-06-02 |  | mradermacher/orca_mini_v6_8b-i1-GGUF,mradermacher/orca_mini_v6_8b-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v6_8b_dpo | pankajmathur/orca_mini_v6_8b_dpo | hf_id | text-generation | 8.03 | llama3 | 2024-06-21 |  | mradermacher/orca_mini_v6_8b_dpo-i1-GGUF,mradermacher/orca_mini_v6_8b_dpo-GGUF |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v7_7b | pankajmathur/orca_mini_v7_7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-20 |  | mradermacher/orca_mini_v7_7b-i1-GGUF,mradermacher/orca_mini_v7_7b-GGUF,Stark2008 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_Syneridol_0.2 | Nexesenex/Llama_3.2_1b_Syneridol_0.2 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_Syneridol_0.2-i1-GGUF,mradermacher/Llama_3.2_1b_Syneri |  |
| open_llm_leaderboard_v2 | DoppelReflEx/L3-8B-R1-WolfCore | DoppelReflEx/L3-8B-R1-WolfCore | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2025-02-28 |  | mradermacher/L3-8B-R1-WolfCore-i1-GGUF,mradermacher/L3-8B-R1-WolfCore-GGUF |  |
| open_llm_leaderboard_v2 | NikolaSigmoid/DeepSeek-R1-Distill-Qwen-1.5B-500 | NikolaSigmoid/DeepSeek-R1-Distill-Qwen-1.5B-500 | hf_id | text-generation | 1.832 | apache-2.0 | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | NikolaSigmoid/AceMath-1.5B-Instruct-dolphin-r1-200 | NikolaSigmoid/AceMath-1.5B-Instruct-dolphin-r1-200 | hf_id | text-generation | 1.603 | apache-2.0 | 2025-03-05 |  |  |  |
| open_llm_leaderboard_v2 | Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL | Nexesenex/pankajmathur_orca_mini_v9_6_1B-instruct-Abliterated-LPL | hf_id |  | 1.236 | llama3.2 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_3b_Kermes_v2.1 | Nexesenex/Llama_3.2_3b_Kermes_v2.1 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-13 |  | mradermacher/Llama_3.2_3b_Kermes_v2.1-i1-GGUF,NexesQuants/Llama_3.2_3b_Kermes_v2 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_3b_Kermes_v2 | Nexesenex/Llama_3.2_3b_Kermes_v2 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-12 |  | mradermacher/Llama_3.2_3b_Kermes_v2-i1-GGUF,mradermacher/Llama_3.2_3b_Kermes_v2- |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_3b_Kermes_v1 | Nexesenex/Llama_3.2_3b_Kermes_v1 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-11 |  | mradermacher/Llama_3.2_3b_Kermes_v1-i1-GGUF,mradermacher/Llama_3.2_3b_Kermes_v1- |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_Synopsys_0.1 | Nexesenex/Llama_3.2_1b_Synopsys_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_Synopsys_0.1-GGUF,mradermacher/Llama_3.2_1b_Synopsys_0 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_Sydonia_0.1 | Nexesenex/Llama_3.2_1b_Sydonia_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_Sydonia_0.1-GGUF,mradermacher/Llama_3.2_1b_Sydonia_0.1 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_SunOrca_V1 | Nexesenex/Llama_3.2_1b_SunOrca_V1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-03-06 |  | mradermacher/Llama_3.2_1b_SunOrca_V1-GGUF |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_RandomLego_RP_R1_0.1 | Nexesenex/Llama_3.2_1b_RandomLego_RP_R1_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | MaziyarPanahi/Llama_3.2_1b_RandomLego_RP_R1_0.1-GGUF,mradermacher/Llama_3.2_1b_R |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_OrcaSun_V1 | Nexesenex/Llama_3.2_1b_OrcaSun_V1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-03-06 |  | mradermacher/Llama_3.2_1b_OrcaSun_V1-GGUF |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_OpenTree_R1_0.1 | Nexesenex/Llama_3.2_1b_OpenTree_R1_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_OpenTree_R1_0.1-i1-GGUF,Nexesenex/Llama_3.2_1b_OpenTre |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_Odyssea_V1 | Nexesenex/Llama_3.2_1b_Odyssea_V1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_Odyssea_V1-GGUF,NexesQuants/Llama_3.2_1b_Odyssea_V1-GG |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_Dolto_0.1 | Nexesenex/Llama_3.2_1b_Dolto_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_Dolto_0.1-i1-GGUF,mradermacher/Llama_3.2_1b_Dolto_0.1- |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.2_1b_AquaSyn_0.1 | Nexesenex/Llama_3.2_1b_AquaSyn_0.1 | hf_id | text-generation | 1.498 | llama3.2 | 2025-02-22 |  | mradermacher/Llama_3.2_1b_AquaSyn_0.1-GGUF,mradermacher/Llama_3.2_1b_AquaSyn_0.1 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Typhoon_v1.03 | Nexesenex/Llama_3.1_8b_Typhoon_v1.03 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Typhoon_v1.03-GGUF,mradermacher/Llama_3.1_8b_Typhoon_v |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Stormeder_v1.04 | Nexesenex/Llama_3.1_8b_Stormeder_v1.04 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Stormeder_v1.04-i1-GGUF,mradermacher/Llama_3.1_8b_Stor |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Smarteaz_V1.01 | Nexesenex/Llama_3.1_8b_Smarteaz_V1.01 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_Smarteaz_V1.01-i1-GGUF,MaziyarPanahi/Llama_3.1_8b_Smar |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Smarteaz_0.2_R1 | Nexesenex/Llama_3.1_8b_Smarteaz_0.2_R1 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-17 |  | mradermacher/Llama_3.x_8b_Smarteaz_0.2_R1-i1-GGUF,mradermacher/Llama_3.1_8b_Smar |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Medusa_v1.01 | Nexesenex/Llama_3.1_8b_Medusa_v1.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_Medusa_v1.01-i1-GGUF,MaziyarPanahi/Llama_3.1_8b_Medusa |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Mediver_V1.01 | Nexesenex/Llama_3.1_8b_Mediver_V1.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_Mediver_V1.01-i1-GGUF,mradermacher/Llama_3.1_8b_Medive |  |
| open_llm_leaderboard_v2 | DeepMount00/Lexora-Medium-7B | DeepMount00/Lexora-Medium-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-09-24 |  | mradermacher/Lexora-Medium-7B-GGUF,DevQuasar/DeepMount00.Lexora-Medium-7B-GGUF,f |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Llama-2-7b-128k | NousResearch/Yarn-Llama-2-7b-128k | hf_id | text-generation | 7.0 |  | 2023-08-31 |  | TheBloke/Yarn-Llama-2-7B-128K-GGUF |  |
| open_llm_leaderboard_v2 | NousResearch/Nous-Hermes-2-Mistral-7B-DPO | NousResearch/Nous-Hermes-2-Mistral-7B-DPO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-18 |  | mradermacher/Nous-Hermes-2-Mistral-7B-DPO-i1-GGUF,mradermacher/Nous-Hermes-2-Mis |  |
| open_llm_leaderboard_v2 | NousResearch/Hermes-2-Pro-Mistral-7B | NousResearch/Hermes-2-Pro-Mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-03-11 |  | backyardai/Hermes-2-Pro-Mistral-7B-GGUF,QuantFactory/Hermes2-Gutenberg2-Mistral- |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Hermedive_V1.01 | Nexesenex/Llama_3.1_8b_Hermedive_V1.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_Hermedive_V1.01-i1-GGUF,mradermacher/Llama_3.1_8b_Herm |  |
| open_llm_leaderboard_v2 | DeepMount00/Llama-3.1-Distilled | DeepMount00/Llama-3.1-Distilled | hf_id | text-generation | 8.03 | llama3 | 2024-10-25 |  | mradermacher/Llama-3.1-Distilled-i1-GGUF,mradermacher/Llama-3.1-Distilled-GGUF,t |  |
| open_llm_leaderboard_v2 | Nitral-AI/Hathor_Tahsin-L3-8B-v0.85 | Nitral-AI/Hathor_Tahsin-L3-8B-v0.85 | hf_id | text-generation | 8.03 | other | 2024-07-09 |  | QuantFactory/Hathor_Tahsin-L3-8B-v0.85-GGUF,bartowski/Hathor_Tahsin-L3-8B-v0.85- |  |
| open_llm_leaderboard_v2 | Nitral-AI/Hathor_Stable-v0.2-L3-8B | Nitral-AI/Hathor_Stable-v0.2-L3-8B | hf_id | text-generation | 8.03 | other | 2024-06-09 |  | mradermacher/Hathor_Stable-v0.2-L3-8B-i1-GGUF,mradermacher/Hathor_Stable-v0.2-L3 |  |
| open_llm_leaderboard_v2 | Delta-Vector/Henbane-7b-attempt2 | Edens-Gate/Henbane-7b-attempt2 | hf_id | text-generation | 7.0 | apache-2.0 | 2024-09-13 |  | mradermacher/Henbane-7b-attempt2-GGUF,mradermacher/Henbane-7b-attempt2-i1-GGUF |  |
| open_llm_leaderboard_v2 | DreadPoor/ONeil-model_stock-8B | DreadPoor/ONeil-model_stock-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-06 |  | mradermacher/ONeil-model_stock-7B-GGUF,mradermacher/ONeil-model_stock-8B-GGUF |  |
| open_llm_leaderboard_v2 | DreadPoor/Alita99-8B-LINEAR | DreadPoor/Alita99-8B-LINEAR | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-25 |  | mradermacher/Alita99-8B-LINEAR-i1-GGUF,mradermacher/Alita99-8B-LINEAR-GGUF,Dread |  |
| open_llm_leaderboard_v2 | DreadPoor/Aspire-8B-model_stock | DreadPoor/Aspire-8B-model_stock | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-09-16 |  | mradermacher/Aspire-8B-model_stock-i1-GGUF,mradermacher/Aspire-8B-model_stock-GG |  |
| open_llm_leaderboard_v2 | DreadPoor/Aurora_faustus-8B-LINEAR | DreadPoor/Aurora_faustus-8B-LINEAR | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-25 |  | mradermacher/Aurora_faustus-8B-LINEAR-i1-GGUF,mradermacher/Aurora_faustus-8B-LIN |  |
| open_llm_leaderboard_v2 | DreadPoor/BaeZel-8B-LINEAR | DreadPoor/BaeZel-8B-LINEAR | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-08 |  | mradermacher/BaeZel-8B-LINEAR-i1-GGUF,mradermacher/BaeZel-8B-LINEAR-GGUF,DreadPo |  |
| open_llm_leaderboard_v2 | DreadPoor/Derivative-8B-Model_Stock | DreadPoor/Derivative-8B-Model_Stock | hf_id | text-generation | 8.03 | apache-2.0 | 2025-01-03 |  | mradermacher/Derivative-8B-Model_Stock-GGUF |  |
| open_llm_leaderboard_v2 | NCSOFT/Llama-VARCO-8B-Instruct | NCSOFT/Llama-VARCO-8B-Instruct | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-12 |  | lemon-mint/Llama-VARCO-8B-Instruct-LLaMAfied-GGUF |  |
| open_llm_leaderboard_v2 | DreadPoor/Heart_Stolen-8B-Model_Stock | DreadPoor/Heart_Stolen-8B-Model_Stock | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-09-09 |  | mradermacher/Heart_Stolen-8B-Model_Stock-i1-GGUF,mradermacher/Heart_Stolen-8B-Mo |  |
| open_llm_leaderboard_v2 | DreadPoor/LemonP-8B-Model_Stock | DreadPoor/LemonP-8B-Model_Stock | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-08 |  | mradermacher/LemonP-8B-Model_Stock-i1-GGUF,mradermacher/LemonP-8B-Model_Stock-GG |  |
| open_llm_leaderboard_v2 | DreadPoor/Trinas_Nectar-8B-model_stock | DreadPoor/Trinas_Nectar-8B-model_stock | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-08-16 |  | mradermacher/Trinas_Nectar-8B-model_stock-GGUF,mradermacher/Trinas_Nectar-8B-mod |  |
| open_llm_leaderboard_v2 | DreadPoor/Zelus-8B-Model_Stock | DreadPoor/Zelus-8B-Model_Stock | hf_id | text-generation | 8.03 | apache-2.0 | 2025-01-15 |  | mradermacher/Zelus-8B-Model_Stock-GGUF |  |
| open_llm_leaderboard_v2 | ECE-ILAB-PRYMMAL/ILAB-Merging-3B-V2 | ECE-ILAB-PRYMMAL/ILAB-Merging-3B-V2 | hf_id | text-generation | 3.821 | apache-2.0 | 2025-03-09 |  | mradermacher/ILAB-Merging-3B-V2-GGUF |  |
| open_llm_leaderboard_v2 | Edgerunners/meta-llama-3-8b-instruct-hf-ortho-baukit-34fail-3000total-bf16 | Edgerunners/meta-llama-3-8b-instruct-hf-ortho-baukit-34fail-3000total-bf16 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-05-12 |  | featherless-ai-quants/Edgerunners-meta-llama-3-8b-instruct-hf-ortho-baukit-34fai |  |
| open_llm_leaderboard_v2 | Mxode/NanoLM-1B-Instruct-v2 | Mxode/NanoLM-1B-Instruct-v2 | hf_id | text-generation | 1.076 | gpl-3.0 | 2024-09-07 |  | mradermacher/NanoLM-1B-Instruct-v2-GGUF,Felladrin/gguf-Q5_K_M-NanoLM-1B-Instruct |  |
| open_llm_leaderboard_v2 | Mxode/NanoLM-1B-Instruct-v1.1 | Mxode/NanoLM-1B-Instruct-v1.1 | hf_id | text-generation | 1.076 | gpl-3.0 | 2024-09-07 |  | mradermacher/NanoLM-1B-Instruct-v1.1-GGUF |  |
| open_llm_leaderboard_v2 | Mxode/NanoLM-0.3B-Instruct-v2 | Mxode/NanoLM-0.3B-Instruct-v2 | hf_id | text-generation | 0.315 | gpl-3.0 | 2024-09-07 |  | mradermacher/NanoLM-0.3B-Instruct-v2-GGUF,Felladrin/gguf-Q5_K_M-NanoLM-0.3B-Inst |  |
| open_llm_leaderboard_v2 | Mxode/NanoLM-0.3B-Instruct-v1.1 | Mxode/NanoLM-0.3B-Instruct-v1.1 | hf_id | text-generation | 0.315 | gpl-3.0 | 2024-09-05 |  | mradermacher/NanoLM-0.3B-Instruct-v1.1-GGUF |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DoberWild_v2.01 | Nexesenex/Llama_3.1_8b_DoberWild_v2.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_DoberWild_v2.01-GGUF,mradermacher/Llama_3.1_8b_DoberWi |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.03 | Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.03 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Hermedive_R1_V1.03-i1-GGUF,mradermacher/Llama_3.1_8b_H |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01 | Nexesenex/Llama_3.1_8b_Hermedive_R1_V1.01 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Hermedive_R1_V1.01-GGUF,mradermacher/Llama_3.1_8b_Herm |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Hermedash_R1_V1.04 | Nexesenex/Llama_3.1_8b_Hermedash_R1_V1.04 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Hermedash_R1_V1.04-GGUF,mradermacher/Llama_3.1_8b_Herm |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Dolerstormed_V1.04 | Nexesenex/Llama_3.1_8b_Dolerstormed_V1.04 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Dolerstormed_V1.04-i1-GGUF,mradermacher/Llama_3.1_8b_D |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Dolermed_V1.01 | Nexesenex/Llama_3.1_8b_Dolermed_V1.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_Dolermed_V1.01-i1-GGUF,mradermacher/Llama_3.1_8b_Doler |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Dolermed_R1_V1.03 | Nexesenex/Llama_3.1_8b_Dolermed_R1_V1.03 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Dolermed_R1_V1.03-GGUF,mradermacher/Llama_3.1_8b_Doler |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_Dolermed_R1_V1.01 | Nexesenex/Llama_3.1_8b_Dolermed_R1_V1.01 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_Dolermed_R1_V1.01-i1-GGUF,MaziyarPanahi/Llama_3.1_8b_D |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DodoWild_v2.10 | Nexesenex/Llama_3.1_8b_DodoWild_v2.10 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_DodoWild_v2.10-i1-GGUF,mradermacher/Llama_3.1_8b_DodoW |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DodoWild_v2.03 | Nexesenex/Llama_3.1_8b_DodoWild_v2.03 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_DodoWild_v2.03-i1-GGUF,mradermacher/Llama_3.1_8b_DodoW |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DodoWild_v2.02 | Nexesenex/Llama_3.1_8b_DodoWild_v2.02 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_DodoWild_v2.02-GGUF,mradermacher/Llama_3.1_8b_DodoWild |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DodoWild_v2.01 | Nexesenex/Llama_3.1_8b_DodoWild_v2.01 | hf_id | text-generation | 8.031 | llama3.1 | 2025-02-27 |  | mradermacher/Llama_3.1_8b_DodoWild_v2.01-GGUF,mradermacher/Llama_3.1_8b_DodoWild |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DoberWild_v2.03 | Nexesenex/Llama_3.1_8b_DoberWild_v2.03 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_DoberWild_v2.03-i1-GGUF,MaziyarPanahi/Llama_3.1_8b_Dob |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DoberWild_v2.02 | Nexesenex/Llama_3.1_8b_DoberWild_v2.02 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-28 |  | mradermacher/Llama_3.1_8b_DoberWild_v2.02-i1-GGUF,MaziyarPanahi/Llama_3.1_8b_Dob |  |
| open_llm_leaderboard_v2 | DeepAutoAI/ldm_soup_Llama-3.1-8B-Inst | DeepAuto-AI/ldm_soup_Llama-3.1-8B-Inst | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-16 |  | mradermacher/ldm_soup_Llama-3.1-8B-Inst-GGUF,mradermacher/ldm_soup_Llama-3.1-8B- |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DobHerWild_R1_v1.1R | Nexesenex/Llama_3.1_8b_DobHerWild_R1_v1.1R | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-18 |  | mradermacher/Llama_3.1_8b_DobHerHard_R1_v1.1-GGUF,mradermacher/Llama_3.1_8b_DobH |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DeepDive_3_R1_Prev_v1.0 | Nexesenex/Llama_3.1_8b_DeepDive_3_R1_Prev_v1.0 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-17 |  | mradermacher/Llama_3.1_8b_DeepDive_3_R1_Prev_v1.0-i1-GGUF,mradermacher/Llama_3.1 |  |
| open_llm_leaderboard_v2 | Nexesenex/Llama_3.1_8b_DeepDive_3_Prev_v1.0 | Nexesenex/Llama_3.1_8b_DeepDive_3_Prev_v1.0 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-17 |  | mradermacher/Llama_3.1_8b_DeepDive_3_Prev_v1.0-GGUF,mradermacher/Llama_3.1_8b_De |  |
| open_llm_leaderboard_v2 | Nexesenex/Dolphin3.0-Llama3.1-1B-abliterated | Nexesenex/Dolphin3.0-Llama3.1-1B-abliterated | hf_id |  | 1.236 | llama3.1 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | NeverSleep/Lumimaid-v0.2-8B | NeverSleep/Lumimaid-v0.2-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-24 |  | Lewdiculous/Lumimaid-v0.2-8B-GGUF-IQ-Imatrix,mradermacher/Lumimaid-v0.2-8B-i1-GG |  |
| open_llm_leaderboard_v2 | Nekochu/Llama-3.1-8B-french-DPO | Nekochu/Llama-3.1-8B-french-DPO | hf_id |  | 8.03 | apache-2.0 | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | NTQAI/Nxcode-CQ-7B-orpo | NTQAI/Nxcode-CQ-7B-orpo | hf_id | text-generation | 7.25 | other | 2024-04-24 |  | legraphista/Nxcode-CQ-7B-orpo-IMat-GGUF,CISCai/Nxcode-CQ-7B-orpo-SOTA-GGUF,Quant |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_8.11B_36Layers-Interleaved | Pretergeek/OpenChat-3.5-0106_8.11B_36Layers-Interleaved | hf_id | text-generation | 8.114 | apache-2.0 | 2024-08-10 |  |  |  |
| open_llm_leaderboard_v2 | Pretergeek/openchat-3.5-0106_Rebased_Mistral-7B-v0.2 | Pretergeek/openchat-3.5-0106_Rebased_Mistral-7B-v0.2 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-21 |  |  |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_9.86B_44Layers-Appended | Pretergeek/OpenChat-3.5-0106_9.86B_44Layers-Appended | hf_id | text-generation | 9.859 | apache-2.0 | 2024-07-27 |  | mradermacher/OpenChat-3.5-0106_BlockExpansion-44Layers-End-GGUF |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_8.99B_40Layers-Interleaved | Pretergeek/OpenChat-3.5-0106_8.99B_40Layers-Interleaved | hf_id | text-generation | 8.987 | apache-2.0 | 2024-08-10 |  |  |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_8.99B_40Layers-Appended | Pretergeek/OpenChat-3.5-0106_8.99B_40Layers-Appended | hf_id | text-generation | 8.987 | apache-2.0 | 2024-07-26 |  | mradermacher/OpenChat-3.5-0106_BlockExpansion-40Layers-End-GGUF |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_8.11B_36Layers-Appended | Pretergeek/OpenChat-3.5-0106_8.11B_36Layers-Appended | hf_id | text-generation | 8.114 | apache-2.0 | 2024-07-26 |  | mradermacher/OpenChat-3.5-0106_BlockExpansion-36Layers-End-GGUF |  |
| open_llm_leaderboard_v2 | PranavHarshan/LaMistral-V4 | PranavHarshan/LaMistral-V4 | hf_id |  | 8.03 | apache-2.0 | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | PocketDoc/Dans-PersonalityEngine-v1.0.0-8b | Dans-Archive/Dans-PersonalityEngine-v1.0.0-8b | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-08 |  | bartowski/Dans-PersonalityEngine-v1.0.0-8b-GGUF,mradermacher/Dans-PersonalityEng |  |
| open_llm_leaderboard_v2 | Dampfinchen/Llama-3.1-8B-Ultra-Instruct | Dampfinchen/Llama-3.1-8B-Ultra-Instruct | hf_id | text-generation | 8.03 | llama3 | 2024-08-26 |  | bartowski/Llama-3.1-8B-Ultra-Instruct-GGUF,mradermacher/Llama-3.1-8B-Ultra-Instr |  |
| open_llm_leaderboard_v2 | Daemontatox/MawaredT1 | MawaredHR/Mawared_T1 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-02 |  | mradermacher/MawaredT1-i1-GGUF,mradermacher/MawaredT1-GGUF |  |
| open_llm_leaderboard_v2 | Deci/DeciLM-7B | Deci/DeciLM-7B | hf_id | text-generation | 7.044 | apache-2.0 | 2023-12-10 |  | mradermacher/DeciLM-7B-i1-GGUF,mradermacher/DeciLM-7B-GGUF,DevQuasar-6/Deci.Deci |  |
| open_llm_leaderboard_v2 | Dans-DiscountModels/mistral-7b-test-merged | Dans-DiscountModels/mistral-7b-test-merged | hf_id |  | 7.0 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3-8b-v21.2-32k | OpenBuddy/openbuddy-llama3-8b-v21.2-32k | hf_id | text-generation | 8.03 | other | 2024-06-18 |  | featherless-ai-quants/OpenBuddy-openbuddy-llama3-8b-v21.2-32k-GGUF,Cran-May/open |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3-8b-v21.1-8k | OpenBuddy/openbuddy-llama3-8b-v21.1-8k | hf_id | text-generation | 8.03 | other | 2024-04-20 |  | mradermacher/openbuddy-llama3-8b-v21.1-8k-GGUF,mradermacher/openbuddy-llama3-8b- |  |
| open_llm_leaderboard_v2 | Open-Orca/Mistral-7B-OpenOrca | Open-Orca/Mistral-7B-OpenOrca | hf_id | text-generation | 7.0 | apache-2.0 | 2023-09-29 |  | TheBloke/Mistral-7B-OpenOrca-GGUF,QuantFactory/Mistral-7B-OpenOrca-GGUF,darshit0 |  |
| open_llm_leaderboard_v2 | OnlyCheeini/greesychat-turbo | OnlyCheeini/greesychat-turbo | hf_id | text-generation | 8.03 | apache-2.0 | 2024-08-26 |  | mradermacher/greesychat-turbo-i1-GGUF,mradermacher/greesychat-turbo-GGUF,feather |  |
| open_llm_leaderboard_v2 | DavieLion/Llama-3.2-1B-SPIN-iter0 | DavieLion/Llama-3.2-1B-SPIN-iter0 | hf_id |  | 1.236 | llama3.2 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | DavieLion/Llama-3.2-1B-SPIN-iter1 | DavieLion/Llama-3.2-1B-SPIN-iter1 | hf_id |  | 1.236 | llama3.2 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | DavieLion/Llama-3.2-1B-SPIN-iter2 | DavieLion/Llama-3.2-1B-SPIN-iter2 | hf_id |  | 1.236 | llama3.2 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | DavieLion/Llama-3.2-1B-SPIN-iter3 | DavieLion/Llama-3.2-1B-SPIN-iter3 | hf_id |  | 1.236 | llama3.2 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | OliveiraJLT/Sagui-7B-Instruct-v0.1 | OliveiraJLT/Sagui-7B-Instruct-v0.1 | hf_id | text-generation | 6.738 | other | 2024-07-17 |  |  |  |
| open_llm_leaderboard_v2 | DebateLabKIT/Llama-3.1-Argunaut-1-8B-SFT | DebateLabKIT/Llama-3.1-Argunaut-1-8B-SFT | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-31 |  | mradermacher/Llama-3.1-Argunaut-1-8B-SFT-i1-GGUF,bartowski/Llama-3.1-Argunaut-1- |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.1-8b-v22.2-131k | OpenBuddy/openbuddy-llama3.1-8b-v22.2-131k | hf_id | text-generation | 8.03 | other | 2024-07-28 |  | mradermacher/openbuddy-llama3.1-8b-v22.2-131k-GGUF,mradermacher/openbuddy-llama3 |  |
| open_llm_leaderboard_v2 | Deci/DeciLM-7B-instruct | Deci/DeciLM-7B-instruct | hf_id | text-generation | 7.044 | apache-2.0 | 2023-12-10 |  | mradermacher/DeciLM-7B-instruct-GGUF,mradermacher/DeciLM-7B-instruct-i1-GGUF,Dev |  |
| open_llm_leaderboard_v2 | DeepAutoAI/Explore_Llama-3.1-8B-Inst | DeepAuto-AI/Explore_Llama-3.1-8B-Inst | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-21 |  | mradermacher/Explore_Llama-3.1-8B-Inst-GGUF,mradermacher/Explore_Llama-3.1-8B-In |  |
| open_llm_leaderboard_v2 | OEvortex/Emotional-llama-8B | OEvortex/Emotional-llama-8B | hf_id | text-generation | 8.03 | llama3 | 2024-05-05 |  | mradermacher/Emotional-llama-8B-GGUF,matrixportalx/Emotional-llama-8B-Q4_K_S-GGU |  |
| open_llm_leaderboard_v2 | Novaciano/La_Mejor_Mezcla-3.2-1B | Novaciano/La_Mejor_Mezcla-3.2-1B | hf_id | text-generation | 1.498 | apache-2.0 | 2025-03-03 |  | mradermacher/La_Mejor_Mezcla-3.2-1B-GGUF,Novaciano/La_Mejor_Mezcla-3.2-1B-Q4_K_M |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Solar-10b-64k | NousResearch/Yarn-Solar-10b-64k | hf_id | text-generation | 10.0 | apache-2.0 | 2024-01-17 |  | MaziyarPanahi/Yarn-Solar-10b-64k-GGUF,tensorblock/NousResearch_Yarn-Solar-10b-64 |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Solar-10b-32k | NousResearch/Yarn-Solar-10b-32k | hf_id | text-generation | 10.0 | apache-2.0 | 2024-01-17 |  | MaziyarPanahi/Yarn-Solar-10b-32k-GGUF,tensorblock/Yarn-Solar-10b-32k-GGUF |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Mistral-7b-64k | NousResearch/Yarn-Mistral-7b-64k | hf_id | text-generation | 7.0 | apache-2.0 | 2023-10-31 |  | TheBloke/Yarn-Mistral-7B-64k-GGUF,FlexingD/yarn-mistral-7B-64k-instruct-alpaca-c |  |
| open_llm_leaderboard_v2 | DeepAutoAI/Explore_Llama-3.2-1B-Inst | DeepAuto-AI/Explore_Llama-3.2-1B-Inst | hf_id | text-generation | 1.236 | apache-2.0 | 2024-10-07 |  | mradermacher/Explore_Llama-3.2-1B-Inst-GGUF |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Mistral-7b-128k | NousResearch/Yarn-Mistral-7b-128k | hf_id | text-generation | 7.0 | apache-2.0 | 2023-10-31 |  | TheBloke/Yarn-Mistral-7B-128k-GGUF,mradermacher/Yarn-Mistral-7b-128k-i1-GGUF,mra |  |
| open_llm_leaderboard_v2 | DeepAutoAI/Explore_Llama-3.2-1B-Inst_v1 | DeepAuto-AI/Explore_Llama-3.2-1B-Inst_v1 | hf_id | text-generation | 1.236 | apache-2.0 | 2024-10-08 |  | mradermacher/Explore_Llama-3.2-1B-Inst_v1-GGUF |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Llama-2-7b-64k | NousResearch/Yarn-Llama-2-7b-64k | hf_id | text-generation | 7.0 |  | 2023-08-30 |  | TheBloke/Yarn-Llama-2-7B-64K-GGUF |  |
| open_llm_leaderboard_v2 | DeepAutoAI/Explore_Llama-3.2-1B-Inst_v1.1 | DeepAuto-AI/Explore_Llama-3.2-1B-Inst_v1.1 | hf_id | text-generation | 1.236 | apache-2.0 | 2024-10-09 |  | mradermacher/Explore_Llama-3.2-1B-Inst_v1.1-GGUF,mradermacher/Explore_Llama-3.2- |  |
| open_llm_leaderboard_v2 | Orion-zhen/Qwen2.5-7B-Instruct-Uncensored | Orion-zhen/Qwen2.5-7B-Instruct-Uncensored | hf_id | text-generation | 7.616 | gpl-3.0 | 2024-09-26 |  | mradermacher/Qwen2.5-7B-Instruct-Uncensored-GGUF,mradermacher/Qwen2.5-7B-Instruc |  |
| open_llm_leaderboard_v2 | Orenguteng/Llama-3.1-8B-Lexi-Uncensored | Orenguteng/Llama-3.1-8B-Lexi-Uncensored | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-26 |  | bartowski/Llama-3.1-8B-Lexi-Uncensored-GGUF,Azerty76/Llama-3.1-8B-Lexi-Uncensore |  |
| open_llm_leaderboard_v2 | OpenScholar/Llama-3.1_OpenScholar-8B | OpenSciLM/Llama-3.1_OpenScholar-8B | hf_id |  | 8.0 | llama3.1 | 2024-11-15 |  |  |  |
| open_llm_leaderboard_v2 | OpenLLM-France/Lucie-7B-Instruct-human-data | OpenLLM-France/Lucie-7B-Instruct-human-data | hf_id | text-generation | 6.707 | apache-2.0 | 2025-01-07 |  | mradermacher/Lucie-7B-Instruct-human-data-GGUF,DevQuasar-7/OpenLLM-France.Lucie- |  |
| open_llm_leaderboard_v2 | OpenLLM-France/Lucie-7B | OpenLLM-France/Lucie-7B | hf_id | text-generation | 6.707 | apache-2.0 | 2024-10-10 |  | Volko76/Lucie-Finetuned-French-Alpaca-Instruct-GGUF,DevQuasar-7/OpenLLM-France.L |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-zero-3b-v21.2-32k | OpenBuddy/openbuddy-zero-3b-v21.2-32k | hf_id | text-generation | 4.769 | other | 2024-06-02 |  | mradermacher/openbuddy-zen-3b-v21.2-32k-GGUF,mradermacher/openbuddy-zen-3b-v21.2 |  |
| open_llm_leaderboard_v2 | Mxode/NanoLM-0.3B-Instruct-v1 | Mxode/NanoLM-0.3B-Instruct-v1 | hf_id | text-generation | 0.315 | gpl-3.0 | 2024-09-03 |  | mradermacher/NanoLM-0.3B-Instruct-v1-GGUF |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.2-3b-v23.2-131k | OpenBuddy/openbuddy-llama3.2-3b-v23.2-131k | hf_id | text-generation | 3.607 | llama3.2 | 2024-10-14 |  | mradermacher/openbuddy-llama3.2-3b-v23.2-131k-i1-GGUF,mradermacher/openbuddy-lla |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.2-1b-v23.1-131k | OpenBuddy/openbuddy-llama3.2-1b-v23.1-131k | hf_id | text-generation | 1.498 | llama3.2 | 2024-10-07 |  | mradermacher/openbuddy-llama3.2-1b-v23.1-131k-i1-GGUF,mradermacher/openbuddy-lla |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.1-8b-v22.3-131k | OpenBuddy/openbuddy-llama3.1-8b-v22.3-131k | hf_id | text-generation | 8.03 | other | 2024-08-16 |  | mradermacher/openbuddy-llama3.1-8b-v22.3-131k-i1-GGUF,mradermacher/openbuddy-lla |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-1e-5 | JayHyeon/Qwen2.5-0.5B-SFT-1e-5 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-1e-4-3ep | JayHyeon/Qwen2.5-0.5B-SFT-1e-4-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-1e-4 | JayHyeon/Qwen2.5-0.5B-SFT-1e-4 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT | JayHyeon/Qwen2.5-0.5B-SFT | hf_id | text-generation | 0.63 | mit | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-MDPO-1epoch_v1 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-MDPO-1epoch_v1 | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-IRPO-1epoch_v1 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-IRPO-1epoch_v1 | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-DPO-1epoch_v1 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT-DPO-1epoch_v1 | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-Instruct-SFT | JayHyeon/Qwen2.5-0.5B-Instruct-SFT | hf_id | text-generation | 0.63 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-RE1-V2C | EpistemeAI/ReasoningCore-3B-RE1-V2C | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-26 |  | mradermacher/ReasoningCore-3B-RE1-V2C-i1-GGUF,mradermacher/ReasoningCore-3B-RE1- |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Athene-codegemma-2-7b-it-alpaca-v1.2 | EpistemeAI2/Athene-codegemma-2-7b-it-alpaca-v1.2 | hf_id | text-generation | 8.538 | apache-2.0 | 2024-08-26 |  | mradermacher/Athene-codegemma-2-7b-it-alpaca-v1.2-i1-GGUF,mradermacher/Athene-co |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-1e-5-3ep | JayHyeon/Qwen2.5-0.5B-SFT-1e-5-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-eDPO-5epoch | JayHyeon/Qwen-0.5B-eDPO-5epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-eDPO-1epoch | JayHyeon/Qwen-0.5B-eDPO-1epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-IRPO-5epoch | JayHyeon/Qwen-0.5B-IRPO-5epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-IRPO-1epoch | JayHyeon/Qwen-0.5B-IRPO-1epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-DPO-5epoch | JayHyeon/Qwen-0.5B-DPO-5epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen-0.5B-DPO-1epoch | JayHyeon/Qwen-0.5B-DPO-1epoch | hf_id | feature-extraction | 0.494 | mit | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | Eric111/CatunaMayo | Eric111/CatunaMayo | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-15 |  | mradermacher/CatunaMayo-GGUF |  |
| open_llm_leaderboard_v2 | Eurdem/Defne-llama3.1-8B | Eurdem/Defne-llama3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-29 |  | MaziyarPanahi/Defne-llama3.1-8B-GGUF,featherless-ai-quants/Eurdem-Defne-llama3.1 |  |
| open_llm_leaderboard_v2 | Isaak-Carter/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-09-20 |  | Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2-gguf,mradermacher |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rouge2-beta10-gamma0.3-lr1.0e-6-scale- | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rouge2-beta10-gamma0.3-lr1.0e-6-scale- | hf_id | text-generation | 8.03 | llama3 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralSynthesis-7B-v0.1 | Kukedlc/NeuralSynthesis-7B-v0.1 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-06 |  | mradermacher/NeuralSynthesis-7B-v0.1-GGUF,featherless-ai-quants/Kukedlc-NeuralSy |  |
| open_llm_leaderboard_v2 | Krystalan/DRT-o1-7B | Krystalan/DRT-7B | hf_id | text-generation | 7.616 | cc-by-nc-sa-4.0 | 2024-12-23 |  | bartowski/DRT-o1-7B-GGUF,mradermacher/DRT-7B-i1-GGUF,mradermacher/DRT-7B-GGUF,mr |  |
| open_llm_leaderboard_v2 | Kquant03/L3-Pneuma-8B | Kquant03/L3-Pneuma-8B | hf_id | text-generation | 8.03 | llama3 | 2024-10-13 |  | DataSoul/L3-Pneuma-8B-Q5_K_M-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Reasoning-Llama-3.1-CoT-RE1-NMT | EpistemeAI/Reasoning-Llama-3.1-CoT-RE1-NMT | hf_id |  | 8.03 | apache-2.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base | Joseph717171/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-02 |  | bartowski/Llama-3.1-SuperNova-8B-Lite_TIES_with_Base-GGUF,mradermacher/Llama-3.1 |  |
| open_llm_leaderboard_v2 | Joseph717171/Hermes-3-Llama-3.1-8B_TIES_with_Base_Embeds_Initialized_to_Special_ | Joseph717171/Hermes-3-Llama-3.1-8B_TIES_with_Base_Embeds_Initialized_to_Special_ | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rougeL-beta10-gamma0.3-lr1.0e-6-scale- | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rougeL-beta10-gamma0.3-lr1.0e-6-scale- | hf_id | text-generation | 8.03 | llama3 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | Isaak-Carter/JOSIEv4o-8b-stage1-v4 | Goekdeniz-Guelmez/JOSIEv4o-8b-stage1-v4 | hf_id |  | 8.03 | apache-2.0 | 2024-08-03 |  |  |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rouge2-beta10-1minus-gamma0.3-rerun | Jimmy19991222/llama-3-8b-instruct-gapo-v2-rouge2-beta10-1minus-gamma0.3-rerun | hf_id | text-generation | 8.03 | llama3 | 2024-09-14 |  |  |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert_p-beta10-gamma0.3-lr1.0e-6-scale- | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert_p-beta10-gamma0.3-lr1.0e-6-scale- | hf_id | text-generation | 8.03 | llama3 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert_f1-beta10-gamma0.3-lr1.0e-6-scale | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert_f1-beta10-gamma0.3-lr1.0e-6-scale | hf_id | text-generation | 8.03 | llama3 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert-f1-beta10-gamma0.3-lr1.0e-6-1minu | Jimmy19991222/llama-3-8b-instruct-gapo-v2-bert-f1-beta10-gamma0.3-lr1.0e-6-1minu | hf_id | text-generation | 8.03 | llama3 | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-MDPO-1epoch_v1 | JayHyeon/Qwen2.5-0.5B-SFT-MDPO-1epoch_v1 | hf_id | feature-extraction | 0.494 | mit | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-DPO-1epoch_v1 | JayHyeon/Qwen2.5-0.5B-SFT-DPO-1epoch_v1 | hf_id | feature-extraction | 0.494 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-7e-5-3ep | JayHyeon/Qwen2.5-0.5B-SFT-7e-5-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-7e-5 | JayHyeon/Qwen2.5-0.5B-SFT-7e-5 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-5e-5-3ep | JayHyeon/Qwen2.5-0.5B-SFT-5e-5-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-5e-5 | JayHyeon/Qwen2.5-0.5B-SFT-5e-5 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-2e-5-3ep | JayHyeon/Qwen2.5-0.5B-SFT-2e-5-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-2e-5 | JayHyeon/Qwen2.5-0.5B-SFT-2e-5 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-2e-4-3ep | JayHyeon/Qwen2.5-0.5B-SFT-2e-4-3ep | hf_id | text-generation | 0.63 | mit | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | JayHyeon/Qwen2.5-0.5B-SFT-2e-4 | JayHyeon/Qwen2.5-0.5B-SFT-2e-4 | hf_id | text-generation | 0.63 | mit | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | Gryphe/Pantheon-RP-1.0-8b-Llama-3 | Gryphe/Pantheon-RP-1.0-8b-Llama-3 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-05-08 |  | mradermacher/Pantheon-RP-1.0-8b-Llama-3-i1-GGUF,mradermacher/Pantheon-RP-1.0-8b- |  |
| open_llm_leaderboard_v2 | HelpingAI/Priya-3B | AI4free/Priya-3B | hf_id | text-generation | 2.81 | other | 2024-12-05 |  | mradermacher/Priya-3B-i1-GGUF,mradermacher/Priya-3B-GGUF |  |
| open_llm_leaderboard_v2 | GenVRadmin/AryaBhatta-GemmaOrca-2-Merged | GenVRadmin/AryaBhatta-GemmaOrca-2-Merged | hf_id | text-generation | 8.538 | mit | 2024-04-09 |  |  |  |
| open_llm_leaderboard_v2 | HelpingAI/Dhanishtha-Large | HelpingAI/Dhanishtha-Large | hf_id | text-generation | 7.613 | apache-2.0 | 2025-02-24 |  | mradermacher/Dhanishtha-Large-i1-GGUF,mradermacher/Dhanishtha-Large-GGUF,cutycat |  |
| open_llm_leaderboard_v2 | GenVRadmin/AryaBhatta-GemmaOrca-Merged | GenVRadmin/AryaBhatta-GemmaOrca-Merged | hf_id | text-generation | 8.538 | mit | 2024-04-01 |  | mradermacher/AryaBhatta-GemmaOrca-Merged-GGUF |  |
| open_llm_leaderboard_v2 | GenVRadmin/AryaBhatta-GemmaUltra-Merged | GenVRadmin/AryaBhatta-GemmaUltra-Merged | hf_id | text-generation | 8.538 | mit | 2024-04-12 |  |  |  |
| open_llm_leaderboard_v2 | HPAI-BSC/Qwen2.5-Aloe-Beta-7B | HPAI-BSC/Qwen2.5-Aloe-Beta-7B | hf_id | question-answering | 7.616 | cc-by-nc-4.0 | 2024-12-09 |  |  |  |
| open_llm_leaderboard_v2 | HPAI-BSC/Llama3.1-Aloe-Beta-8B | HPAI-BSC/Llama3.1-Aloe-Beta-8B | hf_id | question-answering | 8.03 | cc-by-nc-4.0 | 2024-10-30 |  |  |  |
| open_llm_leaderboard_v2 | HPAI-BSC/Llama3-Aloe-8B-Alpha | HPAI-BSC/Llama3-Aloe-8B-Alpha | hf_id | question-answering | 8.03 | cc-by-nc-4.0 | 2024-04-26 |  |  |  |
| open_llm_leaderboard_v2 | Groq/Llama-3-Groq-8B-Tool-Use | Groq/Llama-3-Groq-8B-Tool-Use | hf_id | text-generation | 8.03 | llama3 | 2024-06-24 |  | lmstudio-community/Llama-3-Groq-8B-Tool-Use-GGUF,MaziyarPanahi/Llama-3-Groq-8B-T |  |
| open_llm_leaderboard_v2 | GritLM/GritLM-7B-KTO | GritLM/GritLM-7B-KTO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-16 |  | mradermacher/GritLM-7B-KTO-GGUF,tensorblock/GritLM-7B-KTO-GGUF |  |
| open_llm_leaderboard_v2 | GenVRadmin/llama38bGenZ_Vikas-Merged | GenVRadmin/llama38bGenZ_Vikas-Merged | hf_id | text-generation | 8.03 | mit | 2024-05-22 |  |  |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/josie-7b-v6.0-step2000 | Goekdeniz-Guelmez/josie-7b-v6.0-step2000 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-11 |  | mradermacher/josie-7b-v6.0-step2000-GGUF |  |
| open_llm_leaderboard_v2 | GoToCompany/gemma2-9b-cpt-sahabatai-v1-instruct | GoToCompany/gemma2-9b-cpt-sahabatai-v1-instruct | hf_id |  | 9.242 | gemma | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct | GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct | hf_id |  | 8.03 | llama3 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/j.o.s.i.e.v4o-1.5b-dpo-stage1-v1 | Goekdeniz-Guelmez/j.o.s.i.e.v4o-1.5b-dpo-stage1-v1 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-10-07 |  | mradermacher/j.o.s.i.e.v4o-1.5b-dpo-stage1-v1-GGUF,Goekdeniz-Guelmez/j.o.s.i.e.v |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-09-20 |  | Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2-gguf,mradermacher |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-09-28 |  | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v3-gguf,mradermach |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v2 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-09-28 |  | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v2-gguf,mradermach |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1 | hf_id | text-generation | 1.777 | apache-2.0 | 2024-09-20 |  | Goekdeniz-Guelmez/Josiefied-Qwen2.5-1.5B-Instruct-abliterated-v1-gguf,mradermach |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1 | hf_id | text-generation | 0.63 | apache-2.0 | 2024-11-17 |  | mradermacher/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1-i1-GGUF,mradermacher |  |
| open_llm_leaderboard_v2 | HumanLLMs/Humanish-Qwen2.5-7B-Instruct | HumanLLMs/Human-Like-Qwen2.5-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-05 |  | bartowski/Human-Like-Qwen2.5-7B-Instruct-GGUF,mradermacher/Humanish-Qwen2.5-7B-I |  |
| open_llm_leaderboard_v2 | HumanLLMs/Humanish-LLama3-8B-Instruct | HumanLLMs/Human-Like-LLama3-8B-Instruct | hf_id | text-generation | 8.03 | llama3 | 2024-10-04 |  | bartowski/Human-Like-LLama3-8B-Instruct-GGUF,mradermacher/Human-Like-LLama3-8B-I |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM2-360M-Instruct | HuggingFaceTB/SmolLM2-360M-Instruct | hf_id | text-generation | 0.362 | apache-2.0 | 2024-10-31 |  | bartowski/SmolLM2-360M-Instruct-GGUF,HuggingFaceTB/SmolLM2-360M-Instruct-GGUF,un |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct | hf_id | text-generation | 0.135 | apache-2.0 | 2024-10-31 |  | bartowski/SmolLM2-135M-Instruct-GGUF,unsloth/SmolLM2-135M-Instruct-GGUF,mraderma |  |
| open_llm_leaderboard_v2 | FuJhen/ft-openhermes-25-mistral-7b-irca-dpo-pairs | FuJhen/ft-openhermes-25-mistral-7b-irca-dpo-pairs | hf_id | text-generation | 7.0 | apache-2.0 | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | FuJhen/mistral-instruct-7B-DPO | FuJhen/mistral-instruct-7B-DPO | hf_id |  | 7.0 | apache-2.0 | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | FuJhen/mistral_7b_v0.1_structedData_e2e | FuJhen/mistral_7b_v0.1_structedData_e2e | hf_id |  | 7.0 | apache-2.0 | 2024-09-13 |  |  |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM2-1.7B-Instruct | HuggingFaceTB/SmolLM2-1.7B-Instruct | hf_id | text-generation | 1.711 | apache-2.0 | 2024-10-31 |  | bartowski/SmolLM2-1.7B-Instruct-GGUF,HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF,lm |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralSynthesis-7B-v0.3 | Kukedlc/NeuralSynthesis-7B-v0.3 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-07 |  | mradermacher/NeuralSynthesis-7B-v0.3-GGUF,featherless-ai-quants/Kukedlc-NeuralSy |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM-360M-Instruct | HuggingFaceTB/SmolLM-360M-Instruct | hf_id | text-generation | 0.362 | apache-2.0 | 2024-07-15 |  | mradermacher/SmolLM-360M-Instruct-GGUF,mradermacher/SmolLM-360M-Instruct-i1-GGUF |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM-135M-Instruct | HuggingFaceTB/SmolLM-135M-Instruct | hf_id | text-generation | 0.135 | apache-2.0 | 2024-07-15 |  | HuggingFaceTB/smollm-135M-instruct-v0.2-Q8_0-GGUF,second-state/SmolLM-135M-Instr |  |
| open_llm_leaderboard_v2 | HuggingFaceTB/SmolLM-1.7B-Instruct | HuggingFaceTB/SmolLM-1.7B-Instruct | hf_id | text-generation | 1.711 | apache-2.0 | 2024-07-15 |  | mradermacher/SmolLM-1.7B-Instruct-GGUF,MaziyarPanahi/SmolLM-1.7B-Instruct-GGUF,m |  |
| open_llm_leaderboard_v2 | FuJhen/mistral_7b_v0.1_structedData_viggo | FuJhen/mistral_7b_v0.1_structedData_viggo | hf_id |  | 7.0 | apache-2.0 | 2024-09-13 |  |  |  |
| open_llm_leaderboard_v2 | HuggingFaceH4/zephyr-7b-gemma-v0.1 | HuggingFaceH4/zephyr-7b-gemma-v0.1 | hf_id | text-generation | 8.538 | other | 2024-03-01 |  | MaziyarPanahi/zephyr-7b-gemma-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | FuseAI/FuseChat-Llama-3.1-8B-Instruct | FuseAI/FuseChat-Llama-3.1-8B-Instruct | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-20 |  | bartowski/FuseChat-Llama-3.1-8B-Instruct-GGUF,mradermacher/FuseChat-Llama-3.1-8B |  |
| open_llm_leaderboard_v2 | HoangHa/Pensez-Llama3.1-8B | HoangHa/Pensez-Llama3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-19 |  | mradermacher/Pensez-Llama3.1-8B-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Llama-3-8B-Instruct-v0.9 | MaziyarPanahi/Llama-3-8B-Instruct-v0.9 | hf_id | text-generation | 8.03 | other | 2024-05-30 |  | MaziyarPanahi/Llama-3-8B-Instruct-v0.9-GGUF,tensorblock/Llama-3-8B-Instruct-v0.9 |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-qwen2-7b | MaziyarPanahi/calme-2.2-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.2-qwen2-7b-i1-GGUF,MaziyarPanahi/calme-2.2-qwen2-7b-GGUF,fe |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-phi3-4b | MaziyarPanahi/calme-2.2-phi3-4b | hf_id | text-generation | 3.821 | mit | 2024-05-10 |  | MaziyarPanahi/calme-2.2-phi3-4b-GGUF,mradermacher/calme-2.2-phi3-4b-i1-GGUF,mrad |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-qwen2-7b | MaziyarPanahi/calme-2.1-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.1-qwen2-7b-i1-GGUF,mradermacher/calme-2.1-qwen2-7b-GGUF,Maz |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-phi3.5-4b | MaziyarPanahi/calme-2.1-phi3.5-4b | hf_id | text-generation | 3.821 | mit | 2024-08-23 |  | bartowski/calme-2.1-phi3.5-4b-GGUF,mradermacher/calme-2.1-phi3.5-4b-i1-GGUF,mrad |  |
| open_llm_leaderboard_v2 | EnnoAi/EnnoAi-Pro-Llama-3.1-8B-v1.0 | EnnoAi/EnnoAi-Pro-Llama-3.1-8B-v1.0 | hf_id |  | 8.03 | apache-2.0 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-phi3-4b | MaziyarPanahi/calme-2.1-phi3-4b | hf_id | text-generation | 3.821 | mit | 2024-05-09 |  | MaziyarPanahi/calme-2.1-phi3-4b-GGUF,tensorblock/calme-2.1-phi3-4b-GGUF,Nabokov/ |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Qwen2-7B-Instruct-v0.8 | MaziyarPanahi/calme-2.8-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | MaziyarPanahi/calme-2.8-qwen2-7b-GGUF,featherless-ai-quants/MaziyarPanahi-calme- |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Qwen2-7B-Instruct-v0.1 | MaziyarPanahi/calme-2.1-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.1-qwen2-7b-i1-GGUF,mradermacher/calme-2.1-qwen2-7b-GGUF,Maz |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Llama-3-8B-Instruct-v0.8 | MaziyarPanahi/Llama-3-8B-Instruct-v0.8 | hf_id | text-generation | 8.03 | other | 2024-05-01 |  | MaziyarPanahi/Llama-3-70B-Instruct-v0.1-GGUF,MaziyarPanahi/Llama-3-8B-Instruct-v |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Llama-3-8B-Instruct-v0.10 | MaziyarPanahi/Llama-3-8B-Instruct-v0.10 | hf_id | text-generation | 8.03 | other | 2024-06-04 |  | MaziyarPanahi/Llama-3-8B-Instruct-v0.10-GGUF,tensorblock/Llama-3-8B-Instruct-v0. |  |
| open_llm_leaderboard_v2 | Marsouuu/lareneg3B-ECE-PRYMMAL-Martial | Marsouuu/lareneg3B-ECE-PRYMMAL-Martial | hf_id | text-generation | 3.821 | apache-2.0 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | Marsouuu/lareneg1_78B-ECE-PRYMMAL-Martial | Marsouuu/Qwen1_78-ECE-PRYMMAL-Martial | hf_id | text-generation | 1.777 | apache-2.0 | 2024-10-23 |  | mradermacher/Qwen1_78-ECE-PRYMMAL-Martial-GGUF |  |
| open_llm_leaderboard_v2 | Marsouuu/general3B-ECE-PRYMMAL-Martial | Marsouuu/general3B-ECE-PRYMMAL-Martial | hf_id | text-generation | 3.821 | apache-2.0 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | Epiculous/NovaSpark | Epiculous/NovaSpark | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-13 |  | mradermacher/NovaSpark-i1-GGUF,mradermacher/NovaSpark-GGUF,featherless-ai-quants |  |
| open_llm_leaderboard_v2 | Marsouuu/MiniMathExpert-2_61B-ECE-PRYMMAL-Martial | Marsouuu/MiniMathExpert-2_61B-ECE-PRYMMAL-Martial | hf_id | text-generation | 2.614 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.1-baguette-3b | MaziyarPanahi/calme-3.1-baguette-3b | hf_id | text-generation | 3.085 | other | 2024-11-07 |  | MaziyarPanahi/calme-3.1-baguette-3b-GGUF,tensorblock/calme-3.1-baguette-3b-GGUF, |  |
| open_llm_leaderboard_v2 | ModelCloud/Llama-3.2-1B-Instruct-gptqmodel-4bit-vortex-v1 | ModelCloud/Llama-3.2-1B-Instruct-gptqmodel-4bit-vortex-v1 | hf_id | text-generation | 1.498 | llama3.2 | 2024-10-30 |  |  |  |
| open_llm_leaderboard_v2 | Minami-su/Amara-o2-7B-Qwen | Minami-su/Amara-o2-7B-Qwen | hf_id |  | 7.616 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | Minami-su/Amara-o1-7B-Qwen | Minami-su/Amara-o1-7B-Qwen | hf_id |  | 7.616 | apache-2.0 | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.3-instruct-3b | MaziyarPanahi/calme-3.3-instruct-3b | hf_id | text-generation | 3.086 | other | 2024-11-07 |  | MaziyarPanahi/calme-3.3-instruct-3b-GGUF,mradermacher/calme-3.3-instruct-3b-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.3-baguette-3b | MaziyarPanahi/calme-3.3-baguette-3b | hf_id | text-generation | 3.086 | other | 2024-11-07 |  | MaziyarPanahi/calme-3.3-baguette-3b-GGUF,mradermacher/calme-3.3-baguette-3b-GGUF |  |
| open_llm_leaderboard_v2 | Enno-Ai/EnnoAi-Pro-French-Llama-3-8B-v0.4 | Enno-Ai/EnnoAi-Pro-French-Llama-3-8B-v0.4 | hf_id | text-generation | 8.031 | creativeml-openrail-m | 2024-06-27 |  | mradermacher/EnnoAi-Pro-French-Llama-3-8B-v0.4-GGUF |  |
| open_llm_leaderboard_v2 | Enno-Ai/EnnoAi-Pro-Llama-3-8B | Enno-Ai/EnnoAi-Pro-Llama-3-8B | hf_id | text-generation | 8.031 | creativeml-openrail-m | 2024-07-01 |  | mradermacher/EnnoAi-Pro-Llama-3-8B-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.2-instruct-3b | MaziyarPanahi/calme-3.2-instruct-3b | hf_id | text-generation | 3.086 | other | 2024-11-07 |  | MaziyarPanahi/calme-3.2-instruct-3b-GGUF,mradermacher/calme-3.2-instruct-3b-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.2-baguette-3b | MaziyarPanahi/calme-3.2-baguette-3b | hf_id | text-generation | 3.085 | other | 2024-11-07 |  | MaziyarPanahi/calme-3.2-baguette-3b-GGUF,mradermacher/calme-3.2-baguette-3b-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.1-llamaloi-3b | MaziyarPanahi/calme-3.1-llamaloi-3b | hf_id | text-generation | 3.213 | llama3.2 | 2024-11-07 |  | MaziyarPanahi/calme-3.1-llamaloi-3b-GGUF,mradermacher/calme-3.1-llamaloi-3b-GGUF |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.1-instruct-3b | MaziyarPanahi/calme-3.1-instruct-3b | hf_id | text-generation | 3.086 | other | 2024-11-07 |  | mradermacher/calme-3.1-instruct-3b-GGUF,MaziyarPanahi/calme-3.1-instruct-3b-GGUF |  |
| open_llm_leaderboard_v2 | Enno-Ai/EnnoAi-Pro-Llama-3-8B-v0.3 | Enno-Ai/EnnoAi-Pro-Llama-3-8B-v0.3 | hf_id | text-generation | 8.03 | creativeml-openrail-m | 2024-06-26 |  | mradermacher/EnnoAi-Pro-Llama-3-8B-v0.3-i1-GGUF,mradermacher/EnnoAi-Pro-Llama-3- |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.7-qwen2-7b | MaziyarPanahi/calme-2.7-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.7-qwen2-7b-i1-GGUF,mradermacher/calme-2.7-qwen2-7b-GGUF,Maz |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.6-qwen2-7b | MaziyarPanahi/calme-2.6-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.6-qwen2-7b-i1-GGUF,mradermacher/calme-2.6-qwen2-7b-GGUF,Maz |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.5-qwen2-7b | MaziyarPanahi/calme-2.5-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.5-qwen2-7b-i1-GGUF,mradermacher/calme-2.5-qwen2-7b-GGUF,Maz |  |
| open_llm_leaderboard_v2 | Enno-Ai/EnnoAi-Pro-Llama-3.1-8B-v0.9 | EnnoAi/EnnoAi-Pro-Llama-3.1-8B-v1.0 | hf_id |  | 8.03 | apache-2.0 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | EnnoAi/EnnoAi-7B-French-Instruct-202502 | EnnoAi/EnnoAi-7B-French-Instruct-202502 | hf_id |  | 7.456 | apache-2.0 | 2025-02-11 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.4-qwen2-7b | MaziyarPanahi/calme-2.4-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.4-qwen2-7b-i1-GGUF,MaziyarPanahi/calme-2.4-qwen2-7b-GGUF,mr |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.3-qwen2-7b | MaziyarPanahi/calme-2.3-qwen2-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-27 |  | mradermacher/calme-2.3-qwen2-7b-i1-GGUF,MaziyarPanahi/calme-2.3-qwen2-7b-GGUF,mr |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.3-phi3-4b | MaziyarPanahi/calme-2.3-phi3-4b | hf_id | text-generation | 3.821 | mit | 2024-05-10 |  | MaziyarPanahi/calme-2.3-phi3-4b-GGUF,mradermacher/Phi-3-mini-4k-instruct-v0.3-i1 |  |
| open_llm_leaderboard_v2 | LilRg/ECE-1B-merge-PRYMMAL | LilRg/ECE-1B-merge-PRYMMAL | hf_id |  | 1.777 | apache-2.0 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | LilRg/10PRYMMAL-3B-slerp | LilRg/10PRYMMAL-3B-slerp | hf_id |  | 3.821 | apache-2.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/PRYMMAL-ECE-7B-SLERP-V8 | Lil-R/PRYMMAL-ECE-7B-SLERP-V8 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-28 |  | mradermacher/PRYMMAL-ECE-7B-SLERP-V8-GGUF |  |
| open_llm_leaderboard_v2 | Lil-R/PRYMMAL-ECE-1B-SLERP-V1 | Lil-R/PRYMMAL-ECE-1B-SLERP-V1 | hf_id | text-generation | 1.777 | apache-2.0 | 2024-10-29 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/2_PRYMMAL-ECE-7B-SLERP-V2 | Lil-R/2_PRYMMAL-ECE-7B-SLERP-V2 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/2_PRYMMAL-ECE-7B-SLERP-V1 | Lil-R/2_PRYMMAL-ECE-7B-SLERP-V1 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/2_PRYMMAL-ECE-7B-SLERP | Lil-R/2_PRYMMAL-ECE-7B-SLERP | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-04 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/2_PRYMMAL-ECE-2B-SLERP-V2 | Lil-R/2_PRYMMAL-ECE-2B-SLERP-V2 | hf_id | text-generation | 2.614 | apache-2.0 | 2024-11-05 |  |  |  |
| open_llm_leaderboard_v2 | Lil-R/2_PRYMMAL-ECE-2B-SLERP-V1 | Alyon-AI/2_PRYMMAL-ECE-2B-SLERP-V1 | hf_id | text-generation | 2.614 | apache-2.0 | 2024-11-05 |  |  |  |
| open_llm_leaderboard_v2 | LeroyDyer/_Spydaz_Web_AI_AGI_R1_OmG_Coder | LeroyDyer/_Spydaz_Web_AI_AGI_R1_OmG_Coder | hf_id | text-generation | 7.242 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | LilRg/PRYMMAL-6B-slerp | LilRg/PRYMMAL-6B-slerp | hf_id |  | 3.293 | apache-2.0 | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | LeroyDyer/SpydazWeb_AI_HumanAI_RP | LeroyDyer/SpydazWeb_AI_HumanAI_RP | hf_id | text-generation | 7.242 | apache-2.0 | 2024-10-20 |  | mradermacher/SpydazWeb_AI_HumanAI_RP-i1-GGUF,mradermacher/SpydazWeb_AI_HumanAI_R |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-R1-Llama-3.1-8B-Medical-COT | EpistemeAI/Fireball-R1-Llama-3.1-8B-Medical-COT | hf_id | text-generation | 8.03 | apache-2.0 | 2025-02-16 |  | DevQuasar-9/EpistemeAI.Fireball-R1-Llama-3.1-8B-Medical-COT-GGUF,mradermacher/Fi |  |
| open_llm_leaderboard_v2 | LenguajeNaturalAI/leniachat-qwen2-1.5B-v0 | LenguajeNaturalAI/leniachat-qwen2-1.5B-v0 | hf_id | text-generation | 1.543 | apache-2.0 | 2024-06-16 |  | tensorblock/leniachat-qwen2-1.5B-v0-GGUF,NikolayKozloff/leniachat-qwen2-1.5B-v0- |  |
| open_llm_leaderboard_v2 | LenguajeNaturalAI/leniachat-gemma-2b-v0 | LenguajeNaturalAI/leniachat-gemma-2b-v0 | hf_id | text-generation | 2.506 | apache-2.0 | 2024-04-09 |  |  |  |
| open_llm_leaderboard_v2 | Langboat/Mengzi3-8B-Chat | Langboat/Mengzi3-8B-Chat | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-14 |  | mradermacher/Mengzi3-8B-Chat-i1-GGUF,mradermacher/Mengzi3-8B-Chat-GGUF,featherle |  |
| open_llm_leaderboard_v2 | LLM4Binary/llm4decompile-1.3b-v2 | LLM4Binary/llm4decompile-1.3b-v2 | hf_id | text-generation | 1.346 | mit | 2024-06-18 |  | DevQuasar-7/LLM4Binary.llm4decompile-1.3b-v2-GGUF,tensorblock/llm4decompile-1.3b |  |
| open_llm_leaderboard_v2 | LEESM/llama-3-8b-bnb-4b-kowiki231101 | leesm/llama-3-8b-bnb-4b-kowiki231101 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-08 |  |  |  |
| open_llm_leaderboard_v2 | L-RAGE/3_PRYMMAL-ECE-7B-SLERP-V1 | L-RAGE/3_PRYMMAL-ECE-7B-SLERP-V1 | hf_id | text-generation | 1.777 | apache-2.0 | 2024-10-29 |  |  |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralSynthesis-7b-v0.4-slerp | Kukedlc/NeuralSynthesis-7b-v0.4-slerp | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-12 |  | mradermacher/NeuralSynthesis-7b-v0.4-slerp-i1-GGUF,mradermacher/NeuralSynthesis- |  |
| open_llm_leaderboard_v2 | Magpie-Align/MagpieLM-8B-SFT-v0.1 | Magpie-Align/MagpieLM-8B-SFT-v0.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-15 |  | mradermacher/MagpieLM-8B-SFT-v0.1-i1-GGUF,mradermacher/MagpieLM-8B-SFT-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | Magpie-Align/MagpieLM-8B-Chat-v0.1 | Magpie-Align/MagpieLM-8B-Chat-v0.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-15 |  | mradermacher/MagpieLM-8B-Chat-v0.1-i1-GGUF,mradermacher/MagpieLM-8B-Chat-v0.1-GG |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3.1-8B-Magpie-Align-v0.1 | Magpie-Align/Llama-3.1-8B-Magpie-Align-v0.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-24 |  | mradermacher/Llama-3.1-8B-Magpie-Align-v0.1-i1-GGUF,mradermacher/Llama-3.1-8B-Ma |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3.1-8B-Magpie-Align-SFT-v0.1 | Magpie-Align/Llama-3.1-8B-Magpie-Align-SFT-v0.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-23 |  | mradermacher/Llama-3.1-8B-Magpie-Align-SFT-v0.1-i1-GGUF,mradermacher/Llama-3.1-8 |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3-8B-Magpie-Align-v0.3 | Magpie-Align/Llama-3-8B-Magpie-Align-v0.3 | hf_id | text-generation | 8.03 | llama3 | 2024-07-15 |  | tensorblock/Llama-3-8B-Magpie-Align-v0.3-GGUF |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 | hf_id | text-generation | 8.03 | llama3 | 2024-06-29 |  | mradermacher/Llama-3-8B-Magpie-Pro-MT-UltraDPO2-NT-GGUF,mradermacher/Llama-3-8B- |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3-8B-Magpie-Align-SFT-v0.3 | Magpie-Align/Llama-3-8B-Magpie-Align-SFT-v0.3 | hf_id | text-generation | 8.03 | llama3 | 2024-07-13 |  | tensorblock/Llama-3-8B-Magpie-Align-SFT-v0.3-GGUF |  |
| open_llm_leaderboard_v2 | Magpie-Align/Llama-3-8B-Magpie-Align-SFT-v0.1 | Magpie-Align/Llama-3-8B-Magpie-Align-SFT-v0.1 | hf_id | text-generation | 8.03 | llama3 | 2024-06-06 |  | mradermacher/Llama-3-8B-Magpie-Pro-MT-SFT-v0.1-GGUF,QuantFactory/Llama-3-8B-Magp |  |
| open_llm_leaderboard_v2 | MTSAIR/Cotype-Nano | MTSAIR/Cotype-Nano | hf_id | text-generation | 1.544 | other | 2024-11-22 |  | mradermacher/Cotype-Nano-i1-GGUF,mradermacher/Cotype-Nano-GGUF,DevQuasar-5/MTSAI |  |
| open_llm_leaderboard_v2 | MLP-KTLim/llama-3-Korean-Bllossom-8B | MLP-KTLim/llama-3-Korean-Bllossom-8B | hf_id | text-generation | 8.03 | llama3 | 2024-04-25 |  | mradermacher/llama-3-Korean-Bllossom-8B-GGUF,MLP-KTLim/llama-3-Korean-Bllossom-8 |  |
| open_llm_leaderboard_v2 | M4-ai/TinyMistral-248M-v3 | M4-ai/TinyMistral-248M-v3 | hf_id | text-generation | 0.248 | apache-2.0 | 2024-02-05 |  | mradermacher/TinyMistral-248M-v3-GGUF,tensorblock/M4-ai_TinyMistral-248M-v3-GGUF |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-qwen2.5llamaify-7b-v23.1-200k | OpenBuddy/openbuddy-qwen2.5llamaify-7b-v23.1-200k | hf_id | text-generation | 7.615 | apache-2.0 | 2024-10-04 |  | mradermacher/openbuddy-qwen2.5llamaify-7b-v23.1-200k-i1-GGUF,mradermacher/openbu |  |
| open_llm_leaderboard_v2 | Locutusque/Llama-3-NeuralHercules-5.0-8B | Locutusque/Llama-3-NeuralHercules-5.0-8B | hf_id | text-generation | 8.03 | llama3 | 2024-05-28 |  | mradermacher/Llama-3-NeuralHercules-5.0-8B-i1-GGUF,mradermacher/Llama-3-NeuralHe |  |
| open_llm_leaderboard_v2 | Locutusque/Hercules-6.1-Llama-3.1-8B | Locutusque/Hercules-6.1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-30 |  | bartowski/Hercules-6.1-Llama-3.1-8B-GGUF,mradermacher/Hercules-6.1-Llama-3.1-8B- |  |
| open_llm_leaderboard_v2 | Locutusque/Hercules-6.0-Llama-3.1-8B | Locutusque/Hercules-6.0-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-25 |  | mradermacher/Hercules-6.0-Llama-3.1-8B-i1-GGUF,bartowski/Hercules-6.0-Llama-3.1- |  |
| open_llm_leaderboard_v2 | LimYeri/CodeMind-Llama3.1-8B-unsloth-merged | LimYeri/CodeMind-Llama3.1-8B-unsloth-merged | hf_id | text-generation | 8.03 | mit | 2024-08-31 |  | mradermacher/CodeMind-Llama3.1-8B-unsloth-merged-GGUF,LimYeri/CodeMind-Llama3.1- |  |
| open_llm_leaderboard_v2 | LimYeri/CodeMind-Llama3-8B-unsloth_v4-one-merged | LimYeri/CodeMind-Llama3-8B-unsloth_v4-one-merged | hf_id | text-generation | 8.03 | apache-2.0 | 2024-06-06 |  |  |  |
| open_llm_leaderboard_v2 | LimYeri/CodeMind-Llama3-8B-unsloth_v4-one-DPO-merged | LimYeri/CodeMind-Llama3-8B-unsloth_v4-one-DPO-merged | hf_id | text-generation | 8.03 | apache-2.0 | 2024-06-07 |  |  |  |
| open_llm_leaderboard_v2 | LimYeri/CodeMind-Llama3-8B-unsloth_v2-merged | LimYeri/CodeMind-Llama3-8B-unsloth_v2-merged | hf_id | text-generation | 8.03 | apache-2.0 | 2024-06-04 |  |  |  |
| open_llm_leaderboard_v2 | LilRg/PRYMMAL-slerp-Merge | LilRg/PRYMMAL-slerp-Merge | hf_id |  | 3.821 | apache-2.0 | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Impish_QWEN_7B-1M | SicariusSicariiStuff/Impish_QWEN_7B-1M | hf_id |  | 7.616 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT5-Gen4-gemma-2-9B | zelk12/MT5-Gen4-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-20 |  | mradermacher/MT5-Gen4-gemma-2-9B-GGUF |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Wingless_Imp_8B | SicariusSicariiStuff/Wingless_Imp_8B | hf_id |  | 8.03 | llama3.1 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-gemma-2-2b-it | VAGOsolutions/SauerkrautLM-gemma-2-2b-it | hf_id |  | 2.614 | gemma | 2024-08-03 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-8B | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-8B | hf_id |  | 8.03 | llama3.1 | 2024-08-02 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.1-8B-lora | SkyOrbis/SKY-Ko-Llama3.1-8B-lora | hf_id |  | 8.03 | llama3.1 | 2024-12-31 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-7M-Gen-mistral-7B | BAAI/Infinity-Instruct-7M-Gen-mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-25 |  | mradermacher/Infinity-Instruct-7M-Gen-mistral-7B-i1-GGUF,mradermacher/Infinity-I |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-gemma-2-9b-it | VAGOsolutions/SauerkrautLM-gemma-2-9b-it | hf_id |  | 9.242 | gemma | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Impish_LLAMA_3B | SicariusSicariiStuff/Impish_LLAMA_3B | hf_id |  | 3.213 | llama3.2 | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Eximius_Persona_5B | SicariusSicariiStuff/Eximius_Persona_5B | hf_id |  | 5.821 | llama3.2 | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Dusk_Rainbow | SicariusSicariiStuff/Dusk_Rainbow | hf_id |  | 8.03 | llama3 | 2024-08-16 |  |  |  |
| open_llm_leaderboard_v2 | Sicarius-Prototyping/bacon_and_food | Sicarius-Prototyping/bacon_and_food | hf_id |  | 8.03 | creativeml-openrail-m | 2024-11-22 |  |  |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter3 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter3 | hf_id | text-generation | 9.242 | gemma | 2024-06-29 |  | legraphista/Gemma-2-9B-It-SPPO-Iter3-IMat-GGUF,bartowski/Gemma-2-9B-It-SPPO-Iter |  |
| open_llm_leaderboard_v2 | SpaceYL/ECE_Poirot | SpaceYL/ECE_Poirot | hf_id | text-generation | 1.544 | apache-2.0 | 2025-02-20 |  | mradermacher/ECE_Poirot-i1-GGUF,mradermacher/ECE_Poirot-GGUF,MaziyarPanahi/ECE_P |  |
| open_llm_leaderboard_v2 | SultanR/SmolTulu-1.7b-it-v0 | SultanR/SmolTulu-1.7b-Instruct | hf_id | text-generation | 1.711 | apache-2.0 | 2024-12-01 |  | SultanR/SmolTulu-1.7b-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | SultanR/SmolTulu-1.7b-Reinforced | SultanR/SmolTulu-1.7b-Reinforced | hf_id | text-generation | 1.711 | apache-2.0 | 2024-12-16 |  | mradermacher/SmolTulu-1.7b-Reinforced-GGUF,MaziyarPanahi/SmolTulu-1.7b-Reinforce |  |
| open_llm_leaderboard_v2 | SultanR/SmolTulu-1.7b-Instruct | SultanR/SmolTulu-1.7b-Instruct | hf_id | text-generation | 1.711 | apache-2.0 | 2024-12-01 |  | SultanR/SmolTulu-1.7b-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Llama-3-Instruct-8B-SPPO-Iter1 | UCLA-AGI/Llama-3-Instruct-8B-SPPO-Iter1 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-06-25 |  | mradermacher/Llama-3-Instruct-8B-SPPO-Iter1-i1-GGUF,mradermacher/Llama-3-Instruc |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0625-Qwen2-7B | BAAI/Infinity-Instruct-3M-0625-Qwen2-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-07-09 |  | mradermacher/Infinity-Instruct-3M-0625-Qwen2-7B-GGUF,tensorblock/Infinity-Instru |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0625-Yi-1.5-9B | BAAI/Infinity-Instruct-3M-0625-Yi-1.5-9B | hf_id | text-generation | 8.829 | apache-2.0 | 2024-07-09 |  | wencan-lab/Infinity-Instruct-3M-0625-Yi-1.5-9B-Q4_K_M-GGUF,Cran-May/Infinity-Ins |  |
| open_llm_leaderboard_v2 | zelk12/MT4-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT4-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2025-01-11 |  | zelk12/MT4-Max-Merge_02012025163610-gemma-2-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-7M-0729-Llama3_1-8B | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-8B | hf_id |  | 8.03 | llama3.1 | 2024-08-02 |  |  |  |
| open_llm_leaderboard_v2 | Skywork/Skywork-o1-Open-Llama-3.1-8B | Skywork/Skywork-o1-Open-Llama-3.1-8B | hf_id | text-generation | 8.03 | other | 2024-11-26 |  | bartowski/Skywork-o1-Open-Llama-3.1-8B-GGUF,mradermacher/Skywork-o1-Open-Llama-3 |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch3 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch3 | hf_id |  | 3.213 | llama3.2 | 2024-12-30 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch2 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch2 | hf_id |  | 3.213 | llama3.2 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch1 | SkyOrbis/SKY-Ko-Llama3.2-3B-lora-epoch1 | hf_id |  | 3.213 | llama3.2 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-v2-epoch5 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-v2-epoch5 | hf_id |  | 1.236 | llama3.2 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-v2-epoch3 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-v2-epoch3 | hf_id |  | 1.236 | llama3.2 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-epoch5 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-epoch5 | hf_id |  | 1.236 | llama3 | 2024-12-23 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-7M-0729-mistral-7B | BAAI/Infinity-Instruct-7M-Gen-mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-25 |  | mradermacher/Infinity-Instruct-7M-Gen-mistral-7B-i1-GGUF,mradermacher/Infinity-I |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.1-8B-lora-epoch1 | SkyOrbis/SKY-Ko-Llama3.1-8B-lora-epoch1 | hf_id |  | 8.03 | llama3.1 | 2025-01-02 |  |  |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/smol_llama-101M-GQA | BEE-spoke-data/smol_llama-101M-GQA | hf_id | text-generation | 0.101 | apache-2.0 | 2023-10-26 |  | afrideva/smol_llama-101M-GQA-GGUF |  |
| open_llm_leaderboard_v2 | Sao10K/L3-8B-Stheno-v3.3-32K | Sao10K/L3-8B-Stheno-v3.3-32K | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-22 |  | backyardai/L3-8B-Stheno-v3.3-32K-GGUF,Lewdiculous/L3-8B-Stheno-v3.3-32K-GGUF-IQ- |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/smol_llama-220M-GQA | BEE-spoke-data/smol_llama-220M-GQA | hf_id | text-generation | 0.218 | apache-2.0 | 2023-12-22 |  | afrideva/smol_llama-220M-GQA-GGUF |  |
| open_llm_leaderboard_v2 | Sao10K/L3-8B-Lunaris-v1 | Sao10K/L3-8B-Lunaris-v1 | hf_id | text-generation | 8.03 | llama3 | 2024-06-26 |  | mradermacher/L3-8B-Lunaris-v1-GGUF,mradermacher/L3-8B-Lunaris-v1-i1-GGUF,backyar |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/smol_llama-220M-GQA-fineweb_edu | BEE-spoke-data/smol_llama-220M-GQA-fineweb_edu | hf_id | text-generation | 0.218 | apache-2.0 | 2024-06-08 |  | mattritchey/smol_llama-220M-GQA-fineweb_edu-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/smol_llama-220M-openhermes | BEE-spoke-data/smol_llama-220M-openhermes | hf_id | text-generation | 0.218 | apache-2.0 | 2023-12-30 |  | afrideva/smol_llama-220M-openhermes-GGUF,mradermacher/smol_llama-220M-openhermes |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/tFINE-900m-e16-d32-flan | BEE-spoke-data/tFINE-900m-e16-d32-flan | hf_id | text-generation | 0.887 | apache-2.0 | 2024-09-06 |  |  |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/tFINE-900m-e16-d32-flan-infinity-instruct-7m-T2T_en-1024 | BEE-spoke-data/tFINE-900m-e16-d32-instruct | hf_id | text-generation | 0.887 | apache-2.0 | 2024-09-10 |  |  |  |
| open_llm_leaderboard_v2 | SanjiWatsuki/Silicon-Maid-7B | SanjiWatsuki/Silicon-Maid-7B | hf_id | text-generation | 7.242 | cc-by-4.0 | 2023-12-27 |  | TheBloke/Silicon-Maid-7B-GGUF,mradermacher/Silicon-Maid-7B-i1-GGUF,mradermacher/ |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/tFINE-900m-e16-d32-instruct_2e | BEE-spoke-data/tFINE-900m-e16-d32-instruct_2e | hf_id |  | 0.887 | apache-2.0 | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/tFINE-900m-instruct-orpo | BEE-spoke-data/tFINE-900m-instruct-orpo | hf_id |  | 0.887 | apache-2.0 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-R | Salesforce/LLaMA-3-8B-SFR-Iterative-DPO-R | hf_id | text-generation | 8.03 | llama3 | 2024-05-09 |  | QuantFactory/LLaMA-3-8B-SFR-Iterative-DPO-R-GGUF,mradermacher/LLaMA-3-8B-SFR-Ite |  |
| open_llm_leaderboard_v2 | Ba2han/Llama-Phi-3_DoRA | Ba2han/Llama-Phi-3_DoRA | hf_id | text-generation | 3.821 | mit | 2024-05-15 |  | mradermacher/Llama-Phi-3_DoRA-i1-GGUF,mradermacher/Llama-Phi-3_DoRA-GGUF,Stark20 |  |
| open_llm_leaderboard_v2 | VIRNECT/llama-3-Korean-8B | VIRNECT/llama-3-Korean-8B | hf_id | text-generation | 8.03 | llama3 | 2024-07-17 |  | featherless-ai-quants/VIRNECT-llama-3-Korean-8B-GGUF |  |
| open_llm_leaderboard_v2 | BAAI/OPI-Llama-3.1-8B-Instruct | BAAI/OPI-Llama-3.1-8B-Instruct | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-06 |  | mradermacher/OPI-Llama-3.1-8B-Instruct-GGUF,tensorblock/OPI-Llama-3.1-8B-Instruc |  |
| open_llm_leaderboard_v2 | SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B | SentientAGI/Dobby-Mini-Unhinged-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-22 |  | mradermacher/Dobby-Mini-Unhinged-Llama-3.1-8B-i1-GGUF,mradermacher/Dobby-Mini-Un |  |
| open_llm_leaderboard_v2 | SentientAGI/Dobby-Mini-Leashed-Llama-3.1-8B | SentientAGI/Dobby-Mini-Leashed-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-22 |  | mradermacher/Dobby-Mini-Leashed-Llama-3.1-8B-i1-GGUF,tensorblock/Dobby-Mini-Leas |  |
| open_llm_leaderboard_v2 | SeaLLMs/SeaLLMs-v3-7B-Chat | SeaLLMs/SeaLLMs-v3-7B-Chat | hf_id | text-generation | 7.616 | other | 2024-07-03 |  | mradermacher/SeaLLM3-7B-Chat-GGUF,QuantFactory/SeaLLM3-7B-Chat-GGUF,lightontech/ |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Llama-3-Instruct-8B-SPPO-Iter2 | UCLA-AGI/Llama-3-Instruct-8B-SPPO-Iter2 | hf_id | text-generation | 8.0 | apache-2.0 | 2024-06-25 |  | mradermacher/Llama-3-Instruct-8B-SPPO-Iter2-GGUF,mradermacher/Llama-3-Instruct-8 |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter2 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter2 | hf_id | text-generation | 9.242 | gemma | 2024-06-29 |  | mradermacher/Gemma-2-9B-It-SPPO-Iter2-i1-GGUF,tensorblock/Gemma-2-9B-It-SPPO-Ite |  |
| open_llm_leaderboard_v2 | BEE-spoke-data/Meta-Llama-3-8Bee | BEE-spoke-data/Meta-Llama-3-8Bee | hf_id | text-generation | 8.03 | llama3 | 2024-04-28 |  | mradermacher/Meta-Llama-3-8Bee-i1-GGUF,mradermacher/Meta-Llama-3-8Bee-GGUF,afrid |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-1.5b | VAGOsolutions/SauerkrautLM-1.5b | hf_id | text-generation | 1.544 | apache-2.0 | 2024-06-12 |  | QuantFactory/SauerkrautLM-1.5b-GGUF,mradermacher/SauerkrautLM-1.5b-GGUF,mraderma |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-7b-HerO | VAGOsolutions/SauerkrautLM-7b-HerO | hf_id | text-generation | 7.242 | apache-2.0 | 2023-11-24 |  | TheBloke/SauerkrautLM-7B-HerO-GGUF,mradermacher/SauerkrautLM-7b-HerO-i1-GGUF,mra |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-7b-LaserChat | VAGOsolutions/SauerkrautLM-7b-LaserChat | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-05 |  | mradermacher/SauerkrautLM-7b-LaserChat-i1-GGUF,mradermacher/SauerkrautLM-7b-Lase |  |
| open_llm_leaderboard_v2 | AALF/FuseChat-Llama-3.1-8B-Instruct-preview | FuseAI/FuseChat-Llama-3.1-8B-Instruct | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-20 |  | bartowski/FuseChat-Llama-3.1-8B-Instruct-GGUF,mradermacher/FuseChat-Llama-3.1-8B |  |
| open_llm_leaderboard_v2 | TheDrummer/Ministrations-8B-v1 | TheDrummer/Ministrations-8B-v1 | hf_id |  | 8.02 | other | 2024-11-07 |  |  |  |
| open_llm_leaderboard_v2 | TheDrummer/Llama-3SOME-8B-v2 | BeaverLegacy/Llama-3SOME-8B-v2 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-21 |  | mradermacher/Llama-3SOME-8B-v2-GGUF |  |
| open_llm_leaderboard_v2 | TheDrummer/Gemmasutra-Mini-2B-v1 | TheDrummer/Gemmasutra-Mini-2B-v1 | hf_id |  | 2.614 | other | 2024-08-03 |  |  |  |
| open_llm_leaderboard_v2 | TencentARC/Mistral_Pro_8B_v0.1 | TencentARC/Mistral_Pro_8B_v0.1 | hf_id | text-generation | 8.987 | apache-2.0 | 2024-02-22 |  | mradermacher/Mistral_Pro_8B_v0.1-i1-GGUF,sayhan/Mistral_Pro_8B_v0.1-GGUF,mraderm |  |
| open_llm_leaderboard_v2 | TencentARC/MetaMath-Mistral-Pro | TencentARC/MetaMath-Mistral-Pro | hf_id | text-generation | 8.987 | apache-2.0 | 2024-02-26 |  | mradermacher/MetaMath-Mistral-Pro-GGUF,DevQuasar-3/TencentARC.MetaMath-Mistral-P |  |
| open_llm_leaderboard_v2 | TencentARC/LLaMA-Pro-8B-Instruct | TencentARC/LLaMA-Pro-8B-Instruct | hf_id | text-generation | 8.357 | llama2 | 2024-01-06 |  | TheBloke/LLaMA-Pro-8B-Instruct-GGUF,mradermacher/LLaMA-Pro-8B-Instruct-i1-GGUF,m |  |
| open_llm_leaderboard_v2 | TencentARC/LLaMA-Pro-8B | TencentARC/LLaMA-Pro-8B | hf_id | text-generation | 8.357 | llama2 | 2024-01-05 |  | TheBloke/LLaMA-Pro-8B-GGUF,mradermacher/LLaMA-Pro-8B-i1-GGUF,mradermacher/LLaMA- |  |
| open_llm_leaderboard_v2 | Azure99/blossom-v5-llama3-8b | Azure99/blossom-v5-llama3-8b | hf_id | text-generation | 8.03 | apache-2.0 | 2024-04-20 |  | mradermacher/blossom-v5-llama3-8b-i1-GGUF,mradermacher/blossom-v5-llama3-8b-GGUF |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter2 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter2 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | tensorblock/Mistral7B-PairRM-SPPO-Iter2-GGUF |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter3 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter3 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | mradermacher/Mistral7B-PairRM-SPPO-Iter3-i1-GGUF,mradermacher/Mistral7B-PairRM-S |  |
| open_llm_leaderboard_v2 | Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0 | Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0 | hf_id | text-generation | 8.538 | other | 2024-03-17 |  | mradermacher/Indic-gemma-7b-finetuned-sft-Navarasa-2.0-i1-GGUF,mradermacher/Indi |  |
| open_llm_leaderboard_v2 | TinyLlama/TinyLlama-1.1B-Chat-v0.6 | TinyLlama/TinyLlama-1.1B-Chat-v0.6 | hf_id | text-generation | 1.1 | apache-2.0 | 2023-11-20 |  | afrideva/TinyLlama-1.1B-Chat-v0.6-GGUF,devisri050/TinyLlama-1.1B-Chat-v0.6-Q4_0- |  |
| open_llm_leaderboard_v2 | TinyLlama/TinyLlama-1.1B-Chat-v0.5 | TinyLlama/TinyLlama-1.1B-Chat-v0.5 | hf_id | text-generation | 1.1 | apache-2.0 | 2023-11-20 |  | mradermacher/TinyLlama-1.1B-Chat-v0.5-i1-GGUF,afrideva/TinyLlama-1.1B-Chat-v0.5- |  |
| open_llm_leaderboard_v2 | Tijmen2/cosmosage-v3 | Tijmen2/cosmosage-v3 | hf_id | text-generation | 8.03 | mit | 2024-06-20 |  | mradermacher/cosmosage-v3-i1-GGUF,mradermacher/cosmosage-v3-GGUF,clarkguilty/cos |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V8 | T145/ZEUS-8B-V8 | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-12 |  | mradermacher/ZEUS-8B-V8-i1-GGUF,mradermacher/ZEUS-8B-V8-GGUF |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V7 | T145/ZEUS-8B-V7 | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-10 |  | mradermacher/ZEUS-8B-V7-i1-GGUF,mradermacher/ZEUS-8B-V7-GGUF |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V30 | T145/ZEUS-8B-V30 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-07 |  | mradermacher/ZEUS-8B-V30-i1-GGUF,mradermacher/ZEUS-8B-V30-GGUF |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V22 | T145/ZEUS-8B-V22 | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-09 |  | mradermacher/ZEUS-8B-V22-i1-GGUF,mradermacher/ZEUS-8B-V22-GGUF |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V2-abliterated | T145/ZEUS-8B-V2-abliterated | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-30 |  | mradermacher/ZEUS-8B-V2-abliterated-GGUF,mradermacher/ZEUS-8B-V2-abliterated-i1- |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V17-abliterated-V4 | T145/ZEUS-8B-V17-abliterated-V4 | hf_id | text-generation | 8.03 | llama3.1 | 2025-01-04 |  | mradermacher/ZEUS-8B-V17-abliterated-V4-i1-GGUF,mradermacher/ZEUS-8B-V17-abliter |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V13-abliterated | T145/ZEUS-8B-V13-abliterated | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-31 |  | mradermacher/ZEUS-8B-V13-abliterated-i1-GGUF,mradermacher/ZEUS-8B-V13-abliterate |  |
| open_llm_leaderboard_v2 | T145/ZEUS-8B-V13 | T145/ZEUS-8B-V13 | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-29 |  | mradermacher/ZEUS-8B-V13-GGUF,mradermacher/ZEUS-8B-V13-i1-GGUF |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter1 | UCLA-AGI/Mistral7B-PairRM-SPPO-Iter1 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | tensorblock/Mistral7B-PairRM-SPPO-Iter1-GGUF |  |
| open_llm_leaderboard_v2 | THUDM/glm-4-9b-chat | zai-org/glm-4-9b-chat | hf_id |  | 9.4 | other | 2024-06-04 |  |  |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Mistral7B-PairRM-SPPO | UCLA-AGI/Mistral7B-PairRM-SPPO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-04 |  | mradermacher/Mistral7B-PairRM-SPPO-i1-GGUF,mradermacher/Mistral7B-PairRM-SPPO-GG |  |
| open_llm_leaderboard_v2 | T145/Llama-3.1-8B-Instruct-Zeus | T145/Llama-3.1-8B-Instruct-Zeus | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-28 |  | mradermacher/Llama-3.1-8B-Instruct-Zeus-i1-GGUF,mradermacher/Llama-3.1-8B-Instru |  |
| open_llm_leaderboard_v2 | T145/KRONOS-8B-V2 | T145/KRONOS-8B-V2 | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-08 |  | mradermacher/KRONOS-8B-V2-i1-GGUF,mradermacher/KRONOS-8B-V2-GGUF |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0625-Mistral-7B | BAAI/Infinity-Instruct-3M-0625-Mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-09 |  | mradermacher/Infinity-Instruct-3M-0625-Mistral-7B-i1-GGUF,tensorblock/Infinity-I |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-Gemma-7b | VAGOsolutions/SauerkrautLM-Gemma-7b | hf_id | text-generation | 8.538 | other | 2024-02-27 |  | mradermacher/SauerkrautLM-Gemma-7b-i1-GGUF,mradermacher/SauerkrautLM-Gemma-7b-GG |  |
| open_llm_leaderboard_v2 | Syed-Hasan-8503/Phi-3-mini-4K-instruct-cpo-simpo | Syed-Hasan-8503/Phi-3-mini-4K-instruct-cpo-simpo | hf_id | text-generation | 3.821 | apache-2.0 | 2024-06-24 |  | MaziyarPanahi/Phi-3-mini-4K-instruct-cpo-simpo-GGUF,mradermacher/Phi-3-mini-4K-i |  |
| open_llm_leaderboard_v2 | Telugu-LLM-Labs/Indic-gemma-2b-finetuned-sft-Navarasa-2.0 | Telugu-LLM-Labs/Indic-gemma-2b-finetuned-sft-Navarasa-2.0 | hf_id | text-generation | 2.506 | other | 2024-03-17 |  | mradermacher/Indic-gemma-2b-finetuned-sft-Navarasa-2.0-i1-GGUF,mradermacher/Indi |  |
| open_llm_leaderboard_v2 | TTTXXX01/Mistral-7B-Base-SimPO2-5e-7 | TTTXXX01/Mistral-7B-Base-SimPO2-5e-7 | hf_id |  | 7.242 | apache-2.0 | 2024-08-30 |  |  |  |
| open_llm_leaderboard_v2 | Azure99/blossom-v5.1-9b | Azure99/blossom-v5.1-9b | hf_id | text-generation | 8.829 | apache-2.0 | 2024-05-15 |  | tensorblock/blossom-v5.1-9b-GGUF,mradermacher/blossom-v5.1-9b-GGUF |  |
| open_llm_leaderboard_v2 | TIGER-Lab/Qwen2.5-Math-7B-CFT | TIGER-Lab/Qwen2.5-Math-7B-CFT | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-30 |  | mradermacher/Qwen2.5-Math-7B-CFT-i1-GGUF,mradermacher/Qwen2.5-Math-7B-CFT-GGUF |  |
| open_llm_leaderboard_v2 | TIGER-Lab/MAmmoTH2-7B-Plus | TIGER-Lab/MAmmoTH2-7B-Plus | hf_id | text-generation | 7.242 | mit | 2024-05-06 |  | QuantFactory/MAmmoTH2-7B-Plus-GGUF,mradermacher/MAmmoTH2-7B-Plus-i1-GGUF,mraderm |  |
| open_llm_leaderboard_v2 | TIGER-Lab/AceCoder-Qwen2.5-Coder-7B-Ins-Rule | TIGER-Lab/AceCoder-Qwen2.5-Coder-7B-Ins-Rule | hf_id |  | 7.616 | mit | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter1 | UCLA-AGI/Gemma-2-9B-It-SPPO-Iter1 | hf_id | text-generation | 9.242 | gemma | 2024-06-29 |  | mradermacher/Gemma-2-9B-It-SPPO-Iter1-i1-GGUF,mradermacher/Gemma-2-9B-It-SPPO-It |  |
| open_llm_leaderboard_v2 | TIGER-Lab/AceCodeRM-7B | TIGER-Lab/AceCodeRM-7B | hf_id |  | 7.616 | mit | 2025-02-03 |  |  |  |
| open_llm_leaderboard_v2 | THUDM/glm-4-9b-chat-1m-hf | zai-org/glm-4-9b-chat-1m-hf | hf_id | text-generation | 9.484 | other | 2024-10-24 |  |  |  |
| open_llm_leaderboard_v2 | THUDM/glm-4-9b-chat-1m | zai-org/glm-4-9b-chat-1m | hf_id |  | 9.484 | other | 2024-06-04 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0613-Mistral-7B | BAAI/Infinity-Instruct-3M-0613-Mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-06-21 |  | mradermacher/Infinity-Instruct-3M-0613-Mistral-7B-i1-GGUF,tensorblock/Infinity-I |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-Gemma-2b | VAGOsolutions/SauerkrautLM-Gemma-2b | hf_id | text-generation | 2.506 | other | 2024-03-06 |  | mradermacher/SauerkrautLM-Gemma-2b-i1-GGUF,mradermacher/SauerkrautLM-Gemma-2b-GG |  |
| open_llm_leaderboard_v2 | zelk12/MT2-Gen5-gemma-2-9B | zelk12/MT2-Gen5-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-25 |  | zelk12/MT2-Gen5-gemma-2-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | Cran-May/T.E-8.1 | Cran-May/T.E-8.1 | hf_id | text-generation | 7.616 | cc-by-nc-sa-4.0 | 2024-09-27 |  | mradermacher/T.E-8.1-i1-GGUF,mradermacher/T.E-8.1-GGUF,Lewdiculous/T.E-8.1-GGUF- |  |
| open_llm_leaderboard_v2 | CreitinGameplays/Llama-3.1-8B-R1-v0.1 | CreitinGameplays/Llama-3.1-8B-R1-v0.1 | hf_id | text-generation | 8.03 | mit | 2025-02-19 |  | CreitinGameplays/Llama-3.1-8B-R1-v0.1-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | zelk12/MT2-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT2-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2025-01-07 |  | mradermacher/MT2-Max-Merge_02012025163610-gemma-2-9B-GGUF |  |
| open_llm_leaderboard_v2 | Weyaxi/Einstein-v4-7B | Weyaxi/Einstein-v4-7B | hf_id | text-generation | 7.242 | other | 2024-02-22 |  | mradermacher/Einstein-v4-7B-i1-GGUF,mradermacher/Einstein-v4-7B-GGUF,itlwas/Eins |  |
| open_llm_leaderboard_v2 | Weyaxi/Einstein-v6.1-developed-by-Weyaxi-Llama3-8B | Weyaxi/Einstein-v6.1-developed-by-Weyaxi-Llama3-8B | hf_id | text-generation | 8.03 | other | 2024-06-23 |  |  |  |
| open_llm_leaderboard_v2 | CoolSpring/Qwen2-0.5B-Abyme | CoolSpring/Qwen2-0.5B-Abyme | hf_id | text-generation | 0.494 | apache-2.0 | 2024-07-18 |  | Cran-May/Qwen2-0.5B-Abyme-Q5_K_M-GGUF,CoolSpring/Qwen2-0.5B-Abyme-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | RESMPDEV/EVA-Qwen2.5-1.5B-FRFR | RESMPDEV/EVA-Qwen2.5-1.5B-FRFR | hf_id | text-generation | 1.544 | apache-2.0 | 2024-12-31 |  | mradermacher/EVA-Qwen2.5-1.5B-FRFR-GGUF,mradermacher/EVA-Qwen2.5-1.5B-FRFR-i1-GG |  |
| open_llm_leaderboard_v2 | Weyaxi/Einstein-v7-Qwen2-7B | Weyaxi/Einstein-v7-Qwen2-7B | hf_id | text-generation | 7.616 | other | 2024-06-24 |  | mradermacher/Einstein-v7-Qwen2-7B-i1-GGUF,mradermacher/Einstein-v7-Qwen2-7B-GGUF |  |
| open_llm_leaderboard_v2 | Weyaxi/Einstein-v8-Llama3.2-1B | Weyaxi/Einstein-v8-Llama3.2-1B | hf_id | text-generation | 1.236 | llama3.2 | 2024-09-28 |  | mradermacher/Einstein-v8-Llama3.2-1B-GGUF,mradermacher/Einstein-v8-Llama3.2-1B-i |  |
| open_llm_leaderboard_v2 | CoolSpring/Qwen2-0.5B-Abyme-merge2 | CoolSpring/Qwen2-0.5B-Abyme-merge2 | hf_id | text-generation | 0.63 | apache-2.0 | 2024-07-27 |  |  |  |
| open_llm_leaderboard_v2 | CoolSpring/Qwen2-0.5B-Abyme-merge3 | CoolSpring/Qwen2-0.5B-Abyme-merge3 | hf_id | text-generation | 0.63 | apache-2.0 | 2024-07-27 |  | mradermacher/Qwen2-0.5B-Abyme-merge3-i1-GGUF,mradermacher/Qwen2-0.5B-Abyme-merge |  |
| open_llm_leaderboard_v2 | zake7749/gemma-2-9b-it-chinese-kyara | zake7749/gemma-2-9b-it-chinese-kyara | hf_id | text-generation | 9.242 | gemma | 2025-02-17 |  | AIgotahole/gemma-2-9b-it-chinese-kyara-Q5_K_S-GGUF |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-Math-7B | Qwen/Qwen2-Math-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-08-08 |  | mradermacher/Qwen2-Math-7B-i1-GGUF,DevQuasar-8/Qwen.Qwen2-Math-7B-GGUF,mradermac |  |
| open_llm_leaderboard_v2 | zake7749/gemma-2-2b-it-chinese-kyara-dpo | zake7749/gemma-2-2b-it-chinese-kyara-dpo | hf_id | text-generation | 2.614 | gemma | 2024-08-18 |  |  |  |
| open_llm_leaderboard_v2 | yuvraj17/Llama3-8B-SuperNova-Spectrum-dare_ties | yuvraj17/Llama3-8B-SuperNova-Spectrum-dare_ties | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | DRXD1000/Phoenix-7B | DRXD1000/Phoenix-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-01-10 |  | mradermacher/Phoenix-7B-i1-GGUF,mradermacher/Phoenix-i1-GGUF,mradermacher/Phoeni |  |
| open_llm_leaderboard_v2 | zelk12/MT-Merge3-gemma-2-9B | zelk12/MT-Merge3-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-11 |  | mradermacher/MT-Merge3-gemma-2-9B-GGUF |  |
| open_llm_leaderboard_v2 | Tsunami-th/Tsunami-1.0-7B-Instruct | Tsunami-th/Tsunami-1.0-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-28 |  | mradermacher/Tsunami-1.0-7B-Instruct-i1-GGUF,mradermacher/Tsunami-1.0-7B-Instruc |  |
| open_llm_leaderboard_v2 | Tsunami-th/Tsunami-0.5x-7B-Instruct | Tsunami-th/Tsunami-0.5x-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-15 |  | mradermacher/Tsunami-0.5x-7B-Instruct-i1-GGUF,mradermacher/Tsunami-0.5x-7B-Instr |  |
| open_llm_leaderboard_v2 | Sakalti/Saba-Passthrough-2 | Sakalti/Saba-Passthrough-2 | hf_id | text-generation | 3.087 | apache-2.0 | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | Casual-Autopsy/L3-Umbral-Mind-RP-v2.0-8B | Casual-Autopsy/L3-Umbral-Mind-RP-v2.0-8B | hf_id | text-generation | 8.03 | llama3 | 2024-06-26 |  | mradermacher/L3-Umbral-Mind-RP-v2.0-8B-i1-GGUF,mradermacher/L3-Umbral-Mind-RP-v2 |  |
| open_llm_leaderboard_v2 | Sakalti/QwenTest-7 | Sakalti/QwenTest-7 | hf_id | text-generation | 0.988 | apache-2.0 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/Phi3.5-Comets-3.8B | Sakalti/Phi3.5-Comets-3.8B | hf_id | text-generation | 3.821 | mit | 2024-12-21 |  | mradermacher/Phi3.5-Comets-3.8B-i1-GGUF,mradermacher/Phi3.5-Comets-3.8B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Magro-7B-v1.1 | Sakalti/Magro-7b-v1.1 | hf_id | text-generation | 7.242 | mit | 2024-12-12 |  | mradermacher/Magro-7b-v1.1-i1-GGUF,mradermacher/Magro-7b-v1.1-GGUF |  |
| open_llm_leaderboard_v2 | SaisExperiments/RightSheep-Llama3.2-3B | SaisExperiments/RightSheep-Llama3.2-3B | hf_id |  | 3.213 | llama3.2 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT4-Gen4-gemma-2-9B | zelk12/MT4-Gen4-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2024-12-19 |  | mradermacher/MT4-Gen4-gemma-2-9B-GGUF |  |
| open_llm_leaderboard_v2 | BlackBeenie/Llama-3.1-8B-OpenO1-SFT-v0.1 | YeonwooSung/Llama-3.1-8B-OpenO1-SFT-v0.1 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-28 |  | mradermacher/Llama-3.1-8B-OpenO1-SFT-v0.1-GGUF,mradermacher/Llama-3.1-8B-OpenO1- |  |
| open_llm_leaderboard_v2 | BlackBeenie/Neos-Llama-3.1-8B | YeonwooSung/Neos-Llama-3.1-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/llama-3-yanyuedao-8b-instruct | Sakalti/llama-3-yanyuedao-8b-Instruct | hf_id | text-generation | 8.03 | llama3 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/light-3b-beta | Sakalti/light-3B-beta | hf_id | text-generation | 3.397 | other | 2025-01-14 |  | mradermacher/light-3B-beta-GGUF |  |
| open_llm_leaderboard_v2 | Bllossom/llama-3.2-Korean-Bllossom-AICA-5B | Bllossom/llama-3.2-Korean-Bllossom-AICA-5B | hf_id | image-text-to-text | 5.199 | llama3.2 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | BoltMonkey/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated | BoltMonkey/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-01 |  | mradermacher/NeuralDaredevil-SuperNova-Lite-7B-DARETIES-abliterated-i1-GGUF,Bolt |  |
| open_llm_leaderboard_v2 | CombinHorizon/Rombos-Qwen2.5-7B-Inst-BaseMerge-TIES | CombinHorizon/Rombos-Qwen2.5-7B-Inst-BaseMerge-TIES | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-29 |  | mradermacher/Rombos-Qwen2.5-7B-Inst-BaseMerge-TIES-GGUF |  |
| open_llm_leaderboard_v2 | zelk12/MT3-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT3-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 9.0 | gemma | 2025-01-09 |  | zelk12/MT3-Max-Merge_02012025163610-gemma-2-9B-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-8B-Cobalt | ValiantLabs/Llama3.1-8B-Cobalt | hf_id | text-generation | 8.03 | llama3.1 | 2024-08-16 |  | mradermacher/Llama3.1-8B-Cobalt-i1-GGUF,bartowski/Llama3.1-8B-Cobalt-GGUF,mrader |  |
| open_llm_leaderboard_v2 | BramVanroy/GEITje-7B-ultra | BramVanroy/GEITje-7B-ultra | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-01-27 |  | BramVanroy/GEITje-7B-ultra-GGUF,mradermacher/GEITje-7B-ultra-GGUF,mradermacher/G |  |
| open_llm_leaderboard_v2 | BramVanroy/fietje-2 | BramVanroy/fietje-2 | hf_id | text-generation | 2.78 | mit | 2024-04-09 |  | mradermacher/fietje-2-i1-GGUF,mradermacher/fietje-2-GGUF |  |
| open_llm_leaderboard_v2 | BramVanroy/fietje-2-chat | BramVanroy/fietje-2-chat | hf_id | text-generation | 2.775 | cc-by-nc-4.0 | 2024-04-29 |  | mradermacher/fietje-2-chat-GGUF,mradermacher/fietje-2-chat-i1-GGUF,tensorblock/f |  |
| open_llm_leaderboard_v2 | BramVanroy/fietje-2-instruct | BramVanroy/fietje-2-instruct | hf_id | text-generation | 2.775 | cc-by-nc-4.0 | 2024-04-27 |  | mradermacher/fietje-2-instruct-i1-GGUF,mradermacher/fietje-2-instruct-GGUF,Maziy |  |
| open_llm_leaderboard_v2 | Sakalti/Saba1.5-Pro-3B | Sakalti/Saba1.5-Pro-3B | hf_id | text-generation | 2.9 | apache-2.0 | 2024-12-15 |  | mradermacher/Saba1.5-Pro-3B-i1-GGUF,mradermacher/Saba1.5-Pro-3B-GGUF |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/Llama-PLLuM-8B-base | CYFRAGOVPL/Llama-PLLuM-8B-base-2412 | hf_id |  | 8.03 | llama3.1 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/Llama-PLLuM-8B-chat | CYFRAGOVPL/Llama-PLLuM-8B-chat-2412 | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-07 |  | mradermacher/Llama-PLLuM-8B-chat-2412-i1-GGUF,mradermacher/Llama-PLLuM-8B-chat-G |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-8B-Fireplace2 | ValiantLabs/Llama3.1-8B-Fireplace2 | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-23 |  | mradermacher/Llama3.1-8B-Fireplace2-GGUF,mradermacher/Llama3.1-8B-Fireplace2-i1- |  |
| open_llm_leaderboard_v2 | Replete-AI/L3.1-Pneuma-8B | Third-Space/L3.1-Pneuma-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-09 |  | mradermacher/L3.1-Pneuma-8B-i1-GGUF,mradermacher/L3.1-Pneuma-8B-GGUF |  |
| open_llm_leaderboard_v2 | RLHFlow/LLaMA3-iterative-DPO-final | RLHFlow/LLaMA3-iterative-DPO-final | hf_id | text-generation | 8.03 | llama3 | 2024-05-17 |  | bartowski/LLaMA3-iterative-DPO-final-GGUF,mradermacher/LLaMA3-iterative-DPO-fina |  |
| open_llm_leaderboard_v2 | RLHFlow/ArmoRM-Llama3-8B-v0.1 | RLHFlow/ArmoRM-Llama3-8B-v0.1 | hf_id | text-classification | 7.511 | llama3 | 2024-05-23 |  |  |  |
| open_llm_leaderboard_v2 | ClaudioItaly/intelligence-cod-rag-7b-v3 | ClaudioItaly/intelligence-cod-rag-7b-v3 | hf_id | text-generation | 7.616 | mit | 2024-11-29 |  | ClaudioItaly/intelligence-cod-rag-7b-v3-Q6_K-GGUF,ClaudioItaly/intelligence-cod- |  |
| open_llm_leaderboard_v2 | ClaudioItaly/Evolutionstory-7B-v2.2 | ClaudioItaly/Evolutionstory-7B-v2.2 | hf_id | text-generation | 7.242 | mit | 2024-08-30 |  | mradermacher/Evolutionstory-7B-v2.2-i1-GGUF,mradermacher/Evolutionstory-7B-v2.2- |  |
| open_llm_leaderboard_v2 | Rombo-Org/Rombo-LLM-V2.5-Qwen-7b | Rombo-Org/Rombo-LLM-V2.5-Qwen-7b | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-11 |  | mradermacher/Rombo-LLM-V2.5-Qwen-7b-i1-GGUF,mradermacher/Rombo-LLM-V2.5-Qwen-7b- |  |
| open_llm_leaderboard_v2 | Replete-AI/L3-Pneuma-8B | Third-Space/L3-Pneuma-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-11 |  | mradermacher/L3-Pneuma-8B-i1-GGUF,bartowski/L3-Pneuma-8B-GGUF,mradermacher/L3-Pn |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-8B-ShiningValiant2 | ValiantLabs/Llama3.1-8B-ShiningValiant2 | hf_id | text-generation | 8.03 | llama3.1 | 2024-08-06 |  | bartowski/Llama3.1-8B-ShiningValiant2-GGUF,mradermacher/Llama3.1-8B-ShiningValia |  |
| open_llm_leaderboard_v2 | RESMPDEV/Qwen2-Wukong-0.5B | RESMPDEV/Qwen2-Wukong-0.5B | hf_id | text-generation | 0.63 | apache-2.0 | 2024-06-29 |  |  |  |
| open_llm_leaderboard_v2 | ClaudioItaly/Albacus | ClaudioItaly/Albacus | hf_id | text-generation | 8.987 | mit | 2024-09-08 |  | mradermacher/Albacus-i1-GGUF,mradermacher/Albacus-GGUF,ClaudioItaly/Albacus-Imat |  |
| open_llm_leaderboard_v2 | SaisExperiments/QwOwO-7B-V1 | SaisExperiments/QwOwO-7B-V1 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-26 |  | mradermacher/QwOwO-7B-V1-GGUF,mradermacher/QwOwO-7B-V1-i1-GGUF,bootylordoftherou |  |
| open_llm_leaderboard_v2 | Tsunami-th/Tsunami-0.5-7B-Instruct | Tsunami-th/Tsunami-0.5-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2024-10-11 |  | mradermacher/Tsunami-0.5-7B-Instruct-i1-GGUF,mradermacher/Tsunami-0.5-7B-Instruc |  |
| open_llm_leaderboard_v2 | SaisExperiments/Gemma-2-2B-Stheno-Filtered | SaisExperiments/Gemma-2-2B-Stheno-Filtered | hf_id |  | 2.614 | gemma | 2024-09-04 |  |  |  |
| open_llm_leaderboard_v2 | SaisExperiments/Gemma-2-2B-Opus-Instruct | SaisExperiments/Gemma-2-2B-Opus-Instruct | hf_id |  | 2.614 | gemma | 2024-09-03 |  |  |  |
| open_llm_leaderboard_v2 | Rakuten/RakutenAI-2.0-mini-instruct | Rakuten/RakutenAI-2.0-mini-instruct | hf_id |  | 1.535 | apache-2.0 | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-0 | EpistemeAI/ReasoningCore-3B-0 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-07 |  | DevQuasar-9/EpistemeAI.ReasoningCore-3B-0-GGUF,mradermacher/ReasoningCore-3B-0-i |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-R01 | EpistemeAI/ReasoningCore-3B-R01 | hf_id | text-generation | 3.213 | apache-2.0 | 2025-02-07 |  | mradermacher/ReasoningCore-3B-R01-i1-GGUF,mradermacher/ReasoningCore-3B-R01-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Reasoning-Llama-3.2-1B-Instruct-v1.3 | EpistemeAI/Reasoning-Llama-3.2-1B-Instruct-v1.3 | hf_id | text-generation | 1.236 | apache-2.0 | 2025-02-04 |  | mradermacher/Reasoning-Llama-3.2-1B-Instruct-v1.3-i1-GGUF,mradermacher/Reasoning |  |
| open_llm_leaderboard_v2 | prithivMLmods/GWQ-9B-Preview2 | prithivMLmods/GWQ-9B-Preview2 | hf_id | text-generation | 9.242 | gemma | 2025-01-04 |  | mradermacher/GWQ-9B-Preview2-i1-GGUF,bartowski/GWQ-9B-Preview2-GGUF,mradermacher |  |
| open_llm_leaderboard_v2 | xinchen9/llama3-b8-ft-dis | xinchen9/llama3-b8-ft-dis | hf_id | text-generation | 8.03 | apache-2.0 | 2024-06-28 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/GWQ-9B-Preview | prithivMLmods/GWQ-9B-Preview | hf_id | text-generation | 9.242 | gemma | 2025-01-04 |  | mradermacher/GWQ-9B-Preview-i1-GGUF,mradermacher/GWQ-9B-Preview-GGUF,DevQuasar-2 |  |
| open_llm_leaderboard_v2 | prithivMLmods/GWQ2b | prithivMLmods/GWQ2b | hf_id | text-generation | 2.614 | gemma | 2025-01-09 |  | mradermacher/GWQ2b-i1-GGUF,mradermacher/GWQ2b-GGUF,featherless-ai-quants/prithiv |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-3.2-6B-AlgoCode | prithivMLmods/Llama-3.2-6B-AlgoCode | hf_id | text-generation | 6.339 | llama3.2 | 2025-01-10 |  | mradermacher/Llama-3.2-6B-AlgoCode-i1-GGUF,mradermacher/Llama-3.2-6B-AlgoCode-GG |  |
| open_llm_leaderboard_v2 | yasserrmd/Coder-GRPO-3B | yasserrmd/Coder-GRPO-3B | hf_id | text-generation | 3.086 | apache-2.0 | 2025-02-08 |  | mradermacher/Coder-3B-GGUF,mradermacher/Coder-GRPO-3B-GGUF |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-3.2-3B-Math-Oct | prithivMLmods/Llama-3.2-3B-Math-Oct | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-22 |  | mradermacher/Llama-3.2-3B-Math-Oct-i1-GGUF,mradermacher/Llama-3.2-3B-Math-Oct-GG |  |
| open_llm_leaderboard_v2 | yanng1242/Marcoro14-7B-slerp | yanng1242/Marcoro14-7B-slerp | hf_id |  | 7.242 | apache-2.0 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/FastThink-0.5B-Tiny | prithivMLmods/FastThink-0.5B-Tiny | hf_id | text-generation | 0.494 | apache-2.0 | 2025-01-20 |  | mradermacher/FastThink-0.5B-Tiny-GGUF,prithivMLmods/FastThink-0.5B-Tiny-GGUF,mra |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-3.1-8B-Open-SFT | prithivMLmods/Llama-3.1-8B-Open-SFT | hf_id | text-generation | 8.03 | creativeml-openrail-m | 2024-12-18 |  | bartowski/Llama-3.1-8B-Open-SFT-GGUF,mradermacher/Llama-3.1-8B-Open-SFT-i1-GGUF, |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-3.1-5B-Instruct | prithivMLmods/Llama-3.1-5B-Instruct | hf_id | text-generation | 5.413 | llama3.1 | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-Deepsync-1B | prithivMLmods/Llama-Deepsync-1B | hf_id | text-generation | 1.236 | creativeml-openrail-m | 2024-12-29 |  | mradermacher/Llama-Deepsync-1B-i1-GGUF,MaziyarPanahi/Llama-Deepsync-1B-GGUF,prit |  |
| open_llm_leaderboard_v2 | prithivMLmods/Llama-Deepsync-3B | prithivMLmods/Llama-Deepsync-3B | hf_id | text-generation | 3.213 | creativeml-openrail-m | 2024-12-29 |  | bartowski/Llama-Deepsync-3B-GGUF,mradermacher/Llama-Deepsync-3B-i1-GGUF,mraderma |  |
| open_llm_leaderboard_v2 | EpistemeAI/Reasoning-Llama-3.1-CoT-RE1-NMT-V2-ORPO | EpistemeAI/Reasoning-Llama-3.1-CoT-RE1-NMT-V2-ORPO | hf_id | text-generation | 8.03 | apache-2.0 | 2025-01-31 |  | mradermacher/Reasoning-Llama-3.1-CoT-RE1-NMT-V2-ORPO-i1-GGUF,mradermacher/Reason |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1400k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_1400k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-13 |  |  |  |
| open_llm_leaderboard_v2 | AI4free/Dhanishtha | HelpingAI/Dhanishtha | hf_id | text-generation | 1.777 | apache-2.0 | 2025-02-19 |  | mradermacher/Dhanishtha-GGUF |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_600k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_600k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_600k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_600k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_600k_fineweb | FlofloB/smollm2-135M_pretrained_600k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_400k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_400k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_400k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_400k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_400k_fineweb | FlofloB/smollm2-135M_pretrained_400k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_200k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_200k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_200k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_200k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_800k_fineweb | FlofloB/smollm2-135M_pretrained_800k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-11 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1400k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_1400k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1400k_fineweb | FlofloB/smollm2-135M_pretrained_1400k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-13 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1200k_fineweb | FlofloB/smollm2-135M_pretrained_1200k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1000k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_1000k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1000k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_1000k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | 1TuanPham/T-VisStar-7B-v0.1 | 1TuanPham/T-VisStar-7B-v0.1 | hf_id | text-generation | 7.294 | apache-2.0 | 2024-09-19 |  | mradermacher/T-VisStar-7B-v0.1-i1-GGUF,mradermacher/T-VisStar-7B-v0.1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | Amu/t1-3B | Amu/t1-3B | hf_id | text-generation | 3.397 | mit | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | Amu/t1-1.5B | Amu/t1-1.5B | hf_id | text-generation | 1.777 | mit | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | Alsebay/Qwen2.5-7B-test-novelist | Alsebay/Qwen2.5-7B-test-novelist | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-12 |  | mradermacher/Qwen2.5-7B-test-novelist-GGUF |  |
| open_llm_leaderboard_v2 | FuseAI/FuseChat-7B-v2.0 | FuseAI/FuseChat-7B-v2.0 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-08-13 |  | mradermacher/FuseChat-7B-v2.0-i1-GGUF,mradermacher/FuseChat-7B-v2.0-GGUF |  |
| open_llm_leaderboard_v2 | Ahdoot/Test_StealthThinker | Ahdoot/Test_StealthThinker | hf_id |  | 3.086 | mit | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_1000k_fineweb | FlofloB/smollm2-135M_pretrained_1000k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-11 |  |  |  |
| open_llm_leaderboard_v2 | AIDC-AI/Marco-o1 | ATH-MaaS/Marco-o1 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-13 |  | bartowski/Marco-o1-GGUF,QuantFactory/marco-o1-uncensored-GGUF,mradermacher/Marco |  |
| open_llm_leaderboard_v2 | FlofloB/test_continued_pretraining_Phi-3-mini-4k-instruct_Unsloth_merged_16bit | FlofloB/test_continued_pretraining_Phi-3-mini-4k-instruct_Unsloth_merged_16bit | hf_id | text-generation | 3.821 | apache-2.0 | 2024-11-21 |  | QuiXilver777/test_continued_pretraining_Phi-3-mini-4k-instruct_Unsloth_merged_16 |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2_pretrained_200k_fineweb | FlofloB/smollm2_pretrained_200k_fineweb | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_800k_fineweb_uncovai_selected | FlofloB/smollm2-135M_pretrained_800k_fineweb_uncovai_selected | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-11 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/smollm2-135M_pretrained_800k_fineweb_uncovai_human_removed | FlofloB/smollm2-135M_pretrained_800k_fineweb_uncovai_human_removed | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-math | EpistemeAI2/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-math | hf_id | text-generation | 8.0 | apache-2.0 | 2024-10-11 |  | mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-math-i1-G |  |
| open_llm_leaderboard_v2 | prithivMLmods/COCO-7B-Instruct-1M | prithivMLmods/COCO-7B-Instruct-1M | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-25 |  | mradermacher/COCO-7B-Instruct-1M-i1-GGUF,mradermacher/COCO-7B-Instruct-1M-GGUF,M |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.005-128K-code-COT | EpistemeAI2/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.005-128K-code-COT | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-11 |  | mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.005-128K-code-COT-i1-GG |  |
| open_llm_leaderboard_v2 | prithivMLmods/Codepy-Deepthink-3B | prithivMLmods/Codepy-Deepthink-3B | hf_id | text-generation | 3.213 | creativeml-openrail-m | 2024-12-26 |  | mradermacher/Codepy-Deepthink-3B-i1-GGUF,mradermacher/Codepy-Deepthink-3B-GGUF,Q |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-T1_1 | EpistemeAI/ReasoningCore-3B-T1_1 | hf_id | text-generation | 3.213 | apache-2.0 | 2025-02-06 |  | mradermacher/ReasoningCore-3B-T1_1-i1-GGUF,mradermacher/ReasoningCore-3B-T1_1-GG |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-T1-V1 | EpistemeAI/ReasoningCore-3B-T1-V1 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-10 |  | mradermacher/ReasoningCore-3B-T1-V1-i1-GGUF,mradermacher/ReasoningCore-3B-T1-V1- |  |
| open_llm_leaderboard_v2 | prithivMLmods/Deepthink-Llama-3-8B-Preview | prithivMLmods/Deepthink-Llama-3-8B-Preview | hf_id | text-generation | 8.03 | llama3 | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Deepthink-Reasoning-7B | prithivMLmods/Deepthink-Reasoning-7B | hf_id | text-generation | 7.616 | creativeml-openrail-m | 2024-12-28 |  | bartowski/Deepthink-Reasoning-7B-GGUF,mradermacher/Deepthink-Reasoning-7B-i1-GGU |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-RE1-V2B | EpistemeAI/ReasoningCore-3B-RE1-V2B | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-24 |  | mradermacher/ReasoningCore-3B-RE1-V2B-i1-GGUF,DevQuasar-9/EpistemeAI.ReasoningCo |  |
| open_llm_leaderboard_v2 | prithivMLmods/Elita-0.1-Distilled-R1-abliterated | prithivMLmods/Elita-0.1-Distilled-R1-abliterated | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-09 |  | DevQuasar-9/prithivMLmods.Elita-0.1-Distilled-R1-abliterated-GGUF,Melvin56/Elita |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-RE1-V2 | EpistemeAI/ReasoningCore-3B-RE1-V2 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-18 |  | mradermacher/ReasoningCore-3B-RE1-V2-i1-GGUF,mradermacher/ReasoningCore-3B-RE1-V |  |
| open_llm_leaderboard_v2 | FlofloB/83k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | FlofloB/83k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | hf_id | text-generation | 0.63 | apache-2.0 | 2024-11-26 |  | mattritchey/83k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit |  |
| open_llm_leaderboard_v2 | FlofloB/40k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | FlofloB/40k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | hf_id | text-generation | 0.63 | apache-2.0 | 2024-11-25 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/10k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | FlofloB/10k_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_16bit | hf_id | text-generation | 0.63 | apache-2.0 | 2024-11-25 |  |  |  |
| open_llm_leaderboard_v2 | FlofloB/100k_fineweb_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_ | FlofloB/100k_fineweb_continued_pretraining_Qwen2.5-0.5B-Instruct_Unsloth_merged_ | hf_id | text-generation | 0.63 | apache-2.0 | 2024-11-28 |  |  |  |
| open_llm_leaderboard_v2 | Felladrin/Minueza-32M-UltraChat | Felladrin/Minueza-32M-UltraChat | hf_id | text-generation | 0.033 | apache-2.0 | 2024-02-27 |  | Felladrin/gguf-Minueza-32M-UltraChat |  |
| open_llm_leaderboard_v2 | FINGU-AI/Q-Small-3B | FINGU-AI/Q-Small-3B | hf_id |  | 3.086 | apache-2.0 | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | yuchenxie/ArlowGPT-8B | yuchenxie/ArlowGPT-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-05 |  | mradermacher/ArlowGPT-8B-i1-GGUF,mradermacher/ArlowGPT-8B-GGUF |  |
| open_llm_leaderboard_v2 | FINGU-AI/L3-8B | FINGU-AI/L3-8B | hf_id |  | 8.03 | llama3.1 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | Eric111/CatunaMayo-DPO | Eric111/CatunaMayo-DPO | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-21 |  | mradermacher/CatunaMayo-DPO-GGUF,featherless-ai-quants/Eric111-CatunaMayo-DPO-GG |  |
| open_llm_leaderboard_v2 | yuchenxie/ArlowGPT-3B-Multilingual | yuchenxie/ArlowGPT-3B-Multilingual | hf_id | text-generation | 3.213 | mit | 2024-11-03 |  | mradermacher/ArlowGPT-3B-Multilingual-GGUF |  |
| open_llm_leaderboard_v2 | CarrotAI/Llama-3.2-Rabbit-Ko-3B-Instruct | CarrotAI/Llama-3.2-Rabbit-Ko-3B-Instruct | hf_id | text-generation | 3.213 | llama3.2 | 2024-09-30 |  | mradermacher/Llama-3.2-Rabbit-Ko-3B-Instruct-i1-GGUF,mradermacher/Llama-3.2-Rabb |  |
| open_llm_leaderboard_v2 | sequelbox/gemma-2-9B-MOTH | sequelbox/gemma-2-9B-MOTH | hf_id | text-generation | 9.242 | gemma | 2024-09-09 |  |  |  |
| open_llm_leaderboard_v2 | tianyil1/MistralForCausalLM_Cal_DPO | tianyil1/MistralForCausalLM_Cal_DPO | hf_id |  | 7.242 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | thomas-yanxin/XinYuan-Qwen2.5-7B-0917 | thomas-yanxin/XinYuan-Qwen2.5-7B-0917 | hf_id |  | 7.616 | other | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | shivam9980/mistral-7b-news-cnn-merged | shivam9980/mistral-7b-news-cnn-merged | hf_id | text-generation | 7.0 | apache-2.0 | 2024-03-18 |  |  |  |
| open_llm_leaderboard_v2 | thomas-yanxin/XinYuan-Qwen2-7B-0917 | thomas-yanxin/XinYuan-Qwen2.5-7B-0917 | hf_id |  | 7.616 | other | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | thomas-yanxin/XinYuan-Qwen2-7B | thomas-yanxin/XinYuan-Qwen2-7B | hf_id |  | 7.616 | other | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | thomas-yanxin/XinYuan-Qwen2-1_5B | thomas-yanxin/XinYuan-Qwen2-1_5B | hf_id |  | 1.777 | other | 2024-08-25 |  |  |  |
| open_llm_leaderboard_v2 | theprint/ReWiz-Llama-3.2-3B | theprint/ReWiz-Llama-3.2-3B | hf_id | text-generation | 3.213 | apache-2.0 | 2024-10-18 |  | mradermacher/ReWiz-Llama-3.2-3B-GGUF |  |
| open_llm_leaderboard_v2 | theprint/ReWiz-Llama-3.1-8B-v2 | theprint/ReWiz-Llama-3.1-8B-v2 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-02 |  |  |  |
| open_llm_leaderboard_v2 | sequelbox/Llama3.1-8B-PlumMath | sequelbox/Llama3.1-8B-PlumMath | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-01 |  | mradermacher/Llama3.1-8B-PlumMath-i1-GGUF,mradermacher/Llama3.1-8B-PlumMath-GGUF |  |
| open_llm_leaderboard_v2 | CarrotAI/Llama-3.2-Rabbit-Ko-3B-Instruct-2412 | CarrotAI/Llama-3.2-Rabbit-Ko-3B-Instruct-2412 | hf_id | text-generation | 3.213 | llama3.2 | 2024-12-03 |  | mradermacher/Llama-3.2-Rabbit-Ko-3B-Instruct-2412-i1-GGUF,mradermacher/Llama-3.2 |  |
| open_llm_leaderboard_v2 | theprint/CleverBoi-Llama-3.1-8B-v2 | theprint/CleverBoi-Llama-3.1-8B-v2 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-15 |  |  |  |
| open_llm_leaderboard_v2 | theprint/CleverBoi-7B-v3 | theprint/CleverBoi-7B-v3 | hf_id | text-generation | 7.0 | apache-2.0 | 2024-09-14 |  |  |  |
| open_llm_leaderboard_v2 | skumar9/Llama-medx_v2 | skumar9/Llama-medx_v2 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-04-29 |  | mradermacher/Llama-medx_v2-GGUF,mradermacher/Llama-medx_v2-i1-GGUF,tensorblock/L |  |
| open_llm_leaderboard_v2 | DavieLion/Lllma-3.2-1B | DavieLion/Lllma-3.2-1B | hf_id | text-generation | 1.236 | llama3.2 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-Base-3B-v1 | togethercomputer/RedPajama-INCITE-Base-3B-v1 | hf_id | text-generation | 3.0 | apache-2.0 | 2023-05-04 |  | kikimuncher2/RedPajama-INCITE-Base-3B-v1-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-7B-Instruct | togethercomputer/RedPajama-INCITE-7B-Instruct | hf_id | text-generation | 7.0 | apache-2.0 | 2023-05-05 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-7B-Chat | togethercomputer/RedPajama-INCITE-7B-Chat | hf_id | text-generation | 7.0 | apache-2.0 | 2023-05-04 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-7B-Base | togethercomputer/RedPajama-INCITE-7B-Base | hf_id | text-generation | 7.0 | apache-2.0 | 2023-05-04 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/Llama-2-7B-32K-Instruct | togethercomputer/Llama-2-7B-32K-Instruct | hf_id | text-generation | 7.0 | llama2 | 2023-08-08 |  | TheBloke/Llama-2-7B-32K-Instruct-GGUF,mradermacher/Llama-2-7B-32K-Instruct-i1-GG |  |
| open_llm_leaderboard_v2 | togethercomputer/LLaMA-2-7B-32K | togethercomputer/LLaMA-2-7B-32K | hf_id | text-generation | 7.0 | llama2 | 2023-07-26 |  | mradermacher/LLaMA-2-7B-32K-i1-GGUF,mradermacher/LLaMA-2-7B-32K-GGUF |  |
| open_llm_leaderboard_v2 | togethercomputer/GPT-JT-6B-v1 | togethercomputer/GPT-JT-6B-v1 | hf_id | text-generation | 6.0 | apache-2.0 | 2022-11-24 |  |  |  |
| open_llm_leaderboard_v2 | saishshinde15/TethysAI_Base_Reasoning | saishshinde15/Clyrai_Base_Reasoning | hf_id | text-generation | 3.086 | apache-2.0 | 2025-02-21 |  | mradermacher/TBH.AI_Base_Reasoning-GGUF,mradermacher/TethysAI_Base_Reasoning-GGU |  |
| open_llm_leaderboard_v2 | saishshinde15/TethysAI_Vortex_Reasoning | saishshinde15/Clyrai_Vortex_Reasoning | hf_id | text-generation | 3.086 | apache-2.0 | 2025-02-24 |  | mradermacher/Clyrai_Vortex_Reasoning-i1-GGUF,mradermacher/Clyrai_Vortex_Reasonin |  |
| open_llm_leaderboard_v2 | BlackBeenie/Neos-Gemma-2-9b | YeonwooSung/Neos-Gemma-2-9b | hf_id | text-generation | 9.242 | apache-2.0 | 2024-11-11 |  | mradermacher/Neos-Gemma-2-9b-i1-GGUF,mradermacher/Neos-Gemma-2-9b-GGUF |  |
| open_llm_leaderboard_v2 | DevQuasar/DevQuasar-R1-Uncensored-Llama-8B | DevQuasar-3/DevQuasar-R1-Uncensored-Llama-8B | hf_id | text-generation | 8.03 | mit | 2025-01-28 |  | DevQuasar-4/DevQuasar-R1-Uncensored-Llama-8B-GGUF,mradermacher/DevQuasar-R1-Unce |  |
| open_llm_leaderboard_v2 | senseable/WestLake-7B-v2 | senseable/WestLake-7B-v2 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-01-22 |  | TheBloke/WestLake-7B-v2-GGUF,mradermacher/WestLake-7B-v2-GGUF,froggeric/WestLake |  |
| open_llm_leaderboard_v2 | sequelbox/Llama3.1-8B-MOTH | sequelbox/Llama3.1-8B-MOTH | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-01 |  |  |  |
| open_llm_leaderboard_v2 | BrainWave-ML/llama3.2-3B-maths-orpo | BrainWave-ML/llama3.2-3B-maths-orpo | hf_id | text-generation | 3.0 | apache-2.0 | 2024-10-24 |  |  |  |
| open_llm_leaderboard_v2 | sequelbox/Llama3.1-8B-PlumChat | sequelbox/Llama3.1-8B-PlumChat | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-02 |  | mradermacher/Llama3.1-8B-PlumChat-i1-GGUF,mradermacher/Llama3.1-8B-PlumChat-GGUF |  |
| open_llm_leaderboard_v2 | sequelbox/Llama3.1-8B-PlumCode | sequelbox/Llama3.1-8B-PlumCode | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-02 |  | mradermacher/Llama3.1-8B-PlumCode-GGUF,mradermacher/Llama3.1-8B-PlumCode-i1-GGUF |  |
| open_llm_leaderboard_v2 | sumink/Qwensci | sumink/Qwensci | hf_id |  | 1.543 | other | 2025-01-03 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen6 | sumink/bbhqwen6 | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen5 | sumink/bbhqwen5 | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen4 | sumink/bbhqwen4 | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen3 | sumink/bbhqwen3 | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen2 | sumink/bbhqwen2 | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | sumink/bbhqwen | sumink/bbhqwen | hf_id |  | 3.086 |  | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | stabilityai/stablelm-2-zephyr-1_6b | stabilityai/stablelm-2-zephyr-1_6b | hf_id | text-generation | 1.645 | other | 2024-01-19 |  | second-state/stablelm-2-zephyr-1.6b-GGUF,worthdoing/Stablelm-2-Zephyr-1.6B-GGUF, |  |
| open_llm_leaderboard_v2 | sumink/Qwenmplus | sumink/Qwenmplus | hf_id |  | 1.543 | other | 2025-01-03 |  |  |  |
| open_llm_leaderboard_v2 | sumink/Qwenftmodel | sumink/Qwenftmodel | hf_id |  | 1.544 | other | 2024-12-05 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Komodo-Llama-3.2-3B-v2-fp16 | suayptalha/Komodo-Llama-3.2-3B-v2-fp16 | hf_id | text-generation | 3.213 | apache-2.0 | 2024-11-19 |  | mradermacher/Komodo-Llama-3.2-3B-v2-fp16-i1-GGUF,mradermacher/Komodo-Llama-3.2-3 |  |
| open_llm_leaderboard_v2 | suayptalha/DeepSeek-R1-Distill-Llama-3B | suayptalha/DeepSeek-R1-Distill-Llama-3B | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-23 |  | hassenhamdi/DeepSeek-R1-Distill-Llama-3B-GGUF,MaziyarPanahi/DeepSeek-R1-Distill- |  |
| open_llm_leaderboard_v2 | tannedbum/L3-Nymeria-v2-8B | tannedbum/L3-Nymeria-v2-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-29 |  | mradermacher/L3-Nymeria-v2-8B-i1-GGUF,mradermacher/L3-Nymeria-v2-8B-GGUF,feather |  |
| open_llm_leaderboard_v2 | teknium/OpenHermes-7B | teknium/OpenHermes-7B | hf_id | text-generation | 7.0 | mit | 2023-09-14 |  | tensorblock/teknium_OpenHermes-7B-GGUF,922-SY/xDPO-test-OH-Monika-7b-gguf |  |
| open_llm_leaderboard_v2 | ManoloPueblo/LLM_MERGE_CC2 | ManoloPueblo/LLM_MERGE_CC2 | hf_id |  | 7.242 | apache-2.0 | 2024-11-02 |  |  |  |
| open_llm_leaderboard_v2 | teknium/CollectiveCognition-v1.1-Mistral-7B | teknium/CollectiveCognition-v1.1-Mistral-7B | hf_id | text-generation | 7.0 | apache-2.0 | 2023-10-04 |  | TheBloke/CollectiveCognition-v1.1-Mistral-7B-GGUF |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-R1-Qwen-1.5b | Danielbrdz/Barcenas-R1-Qwen-1.5b | hf_id | text-generation | 1.777 | mit | 2025-01-26 |  | mradermacher/Barcenas-R1-Qwen-1.5b-i1-GGUF,mradermacher/Barcenas-R1-Qwen-1.5b-GG |  |
| open_llm_leaderboard_v2 | tannedbum/L3-Rhaenys-8B | tannedbum/L3-Rhaenys-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-31 |  | mradermacher/L3-Rhaenys-8B-i1-GGUF,bartowski/L3-Rhaenys-8B-GGUF,mradermacher/L3- |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-Chat-3B-v1 | togethercomputer/RedPajama-INCITE-Chat-3B-v1 | hf_id | text-generation | 3.0 | apache-2.0 | 2023-05-05 |  | pranil00/ONIX-RedPajama-INCITE-Chat-3B-v1-GGUF,tensorblock/togethercomputer_RedP |  |
| open_llm_leaderboard_v2 | tannedbum/L3-Nymeria-Maid-8B | tannedbum/L3-Nymeria-Maid-8B | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-06-21 |  | mradermacher/L3-Nymeria-Maid-8B-i1-GGUF,MaziyarPanahi/L3-Nymeria-Maid-8B-GGUF,mr |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-Llama3-8b-ORPO | Danielbrdz/Barcenas-Llama3-8b-ORPO | hf_id | text-generation | 8.03 | other | 2024-04-29 |  | mradermacher/Barcenas-Llama3-8b-ORPO-GGUF,tensorblock/Barcenas-Llama3-8b-ORPO-GG |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-3b-GRPO | Danielbrdz/Barcenas-3b-GRPO | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-08 |  | mradermacher/Barcenas-3b-GRPO-i1-GGUF,mradermacher/Barcenas-3b-GRPO-GGUF |  |
| open_llm_leaderboard_v2 | Corianas/Neural-Mistral-7B | Corianas/Neural-Mistral-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-03-05 |  | featherless-ai-quants/Corianas-Neural-Mistral-7B-GGUF,mradermacher/Neural-Mistra |  |
| open_llm_leaderboard_v2 | Corianas/Quokka_2.7b | Corianas/Quokka_2.7b | hf_id | text-generation | 2.786 | apache-2.0 | 2023-03-30 |  | mradermacher/Quokka_2.7b-i1-GGUF,mradermacher/Quokka_2.7b-GGUF |  |
| open_llm_leaderboard_v2 | Corianas/llama-3-reactor | Corianas/llama-3-reactor | hf_id | text-generation | 8.03 | apache-2.0 | 2024-07-20 |  |  |  |
| open_llm_leaderboard_v2 | sumink/qwft | sumink/qwft | hf_id |  | 7.616 | other | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Taurus-Opus-7B | prithivMLmods/Taurus-Opus-7B | hf_id | text-generation | 7.456 | apache-2.0 | 2025-01-25 |  | mradermacher/Taurus-Opus-7B-i1-GGUF,mradermacher/Taurus-Opus-7B-GGUF |  |
| open_llm_leaderboard_v2 | weathermanj/Menda-3b-750 | weathermanj/Menda-3b-750 | hf_id | text-generation | 3.086 | other | 2025-03-09 |  | mradermacher/Menda-3b-750-GGUF |  |
| open_llm_leaderboard_v2 | weathermanj/Menda-3B-500 | weathermanj/Menda-3B-500 | hf_id | text-generation | 3.086 | other | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | 1TuanPham/T-VisStar-v0.1 | 1TuanPham/T-VisStar-7B-v0.1 | hf_id | text-generation | 7.294 | apache-2.0 | 2024-09-19 |  | mradermacher/T-VisStar-7B-v0.1-i1-GGUF,mradermacher/T-VisStar-7B-v0.1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sqweeks-7B-Instruct | prithivMLmods/Sqweeks-7B-Instruct | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-05 |  | mradermacher/Sqweeks-7B-Instruct-i1-GGUF,DevQuasar-2/prithivMLmods.Sqweeks-7B-In |  |
| open_llm_leaderboard_v2 | vonjack/Phi-3-mini-4k-instruct-LLaMAfied | vonjack/Phi-3-mini-4k-instruct-LLaMAfied | hf_id | text-generation | 3.821 | mit | 2024-04-24 |  | mradermacher/Phi-3-mini-4k-instruct-LLaMAfied-i1-GGUF,mradermacher/Phi-3-mini-4k |  |
| open_llm_leaderboard_v2 | vonjack/MobileLLM-125M-HF | vonjack/MobileLLM-125M-HF | hf_id | text-generation | 0.125 | cc-by-nc-4.0 | 2024-11-15 |  | mradermacher/MobileLLM-125M-HF-GGUF |  |
| open_llm_leaderboard_v2 | voidful/smol-360m-ft | voidful/smol-360m-ft | hf_id | text-generation | 0.362 | apache-2.0 | 2024-11-24 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/Roleplay-Llama-3-8B | vicgalle/Roleplay-Llama-3-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-04-19 |  | mradermacher/Roleplay-Llama-3-8B-GGUF,mradermacher/Roleplay-Llama-3-8B-i1-GGUF,t |  |
| open_llm_leaderboard_v2 | prithivMLmods/Triangulum-5B | prithivMLmods/Triangulum-5B | hf_id | text-generation | 5.413 | creativeml-openrail-m | 2024-12-31 |  | mradermacher/Triangulum-5B-GGUF,mradermacher/Triangulum-5B-i1-GGUF,prithivMLmods |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Alpaca-Llama3.1.07-8B-Philos-Math-KTO-beta | EpistemeAI/Fireball-Alpaca-Llama3.1.07-8B-Philos-Math-KTO-beta | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-12 |  | QuantFactory/Fireball-Llama-3.1-8B-Philos-Math-v0.1-GGUF,mradermacher/Fireball-A |  |
| open_llm_leaderboard_v2 | prithivMLmods/Tulu-MathLingo-8B | prithivMLmods/Tulu-MathLingo-8B | hf_id | text-generation | 8.03 | creativeml-openrail-m | 2024-12-23 |  | bartowski/Tulu-MathLingo-8B-GGUF,mradermacher/Tulu-MathLingo-8B-i1-GGUF,mraderma |  |
| open_llm_leaderboard_v2 | vicgalle/Humanish-RP-Llama-3.1-8B | vicgalle/Humanish-Roleplay-Llama-3.1-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-08-03 |  | mradermacher/Humanish-Roleplay-Llama-3.1-8B-i1-GGUF,mradermacher/Humanish-Rolepl |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-HybridMini-v1.3 | prithivMLmods/Viper-Coder-HybridMini-v1.3 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-21 |  | mradermacher/Viper-Coder-HybridMini-v1.3-i1-GGUF,mradermacher/Viper-Coder-Hybrid |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-LCoT-3B-Instruct | prithivMLmods/QwQ-LCoT-3B-Instruct | hf_id | text-generation | 3.086 | creativeml-openrail-m | 2024-12-12 |  | mradermacher/QwQ-LCoT-3B-Instruct-i1-GGUF,mradermacher/QwQ-LCoT-3B-Instruct-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Llama-3.2-3B-Agent007-Coder | EpistemeAI/Llama-3.2-3B-Agent007-Coder | hf_id | text-generation | 3.213 | apache-2.0 | 2024-10-08 |  | mradermacher/Llama-3.2-3B-Agent007-Coder-i1-GGUF,mradermacher/Llama-3.2-3B-Agent |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Opus-7B-Exp | prithivMLmods/Megatron-Opus-7B-Exp | hf_id | text-generation | 7.456 | llama3.1 | 2025-02-03 |  | mradermacher/Megatron-Opus-7B-Exp-i1-GGUF,mradermacher/Megatron-Opus-7B-Exp-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-R1.1-Llama-3.1-8B | EpistemeAI/Fireball-R1.1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-27 |  | mradermacher/Fireball-R1.1-Llama-3.1-8B-GGUF,mradermacher/Fireball-R1.1-Llama-3. |  |
| open_llm_leaderboard_v2 | xMaulana/FinMatcha-3B-Instruct | xMaulana/FinMatcha-3B-Instruct | hf_id | text-generation | 3.213 | apache-2.0 | 2024-09-29 |  | mradermacher/FinMatcha-3B-Instruct-i1-GGUF,mradermacher/FinMatcha-3B-Instruct-GG |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-R1-Llama-3.1-8B | EpistemeAI/Fireball-R1-Llama-3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2025-02-11 |  | mradermacher/Fireball-R1-Llama-3.1-8B-i1-GGUF,mradermacher/Fireball-R1-Llama-3.1 |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-LCoT-7B-Instruct | prithivMLmods/QwQ-LCoT-7B-Instruct | hf_id | text-generation | 7.616 | creativeml-openrail-m | 2024-12-14 |  | bartowski/QwQ-LCoT-7B-Instruct-GGUF,mradermacher/QwQ-LCoT-7B-Instruct-i1-GGUF,mr |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-MathOct-7B | prithivMLmods/QwQ-MathOct-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-11 |  | mradermacher/QwQ-MathOct-7B-i1-GGUF,mradermacher/QwQ-MathOct-7B-GGUF,DevQuasar-2 |  |
| open_llm_leaderboard_v2 | win10/Llama-3.2-3B-Instruct-24-9-29 | win10/Llama-3.2-3B-Instruct-24-9-29 | hf_id | text-generation | 3.213 | llama3.2 | 2024-09-29 |  | mradermacher/Llama-3.2-3B-Instruct-24-9-29-i1-GGUF,mradermacher/Llama-3.2-3B-Ins |  |
| open_llm_leaderboard_v2 | prithivMLmods/Qwen-7B-Distill-Reasoner | prithivMLmods/Qwen-7B-Distill-Reasoner | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-28 |  | mradermacher/Qwen-7B-Distill-Reasoner-i1-GGUF,mradermacher/Qwen-7B-Distill-Reaso |  |
| open_llm_leaderboard_v2 | weathermanj/Menda-3b-Optim-200 | weathermanj/Menda-3b-Optim-200 | hf_id | text-generation | 3.086 | other | 2025-03-10 |  | mattritchey/Menda-3b-Optim-200-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | prithivMLmods/SmolLM2-CoT-360M | prithivMLmods/SmolLM2-CoT-360M | hf_id | text-generation | 0.362 | apache-2.0 | 2025-01-05 |  | reaperdoesntknow/SMOLM2Prover-GGUF,DevQuasar-6/prithivMLmods.SmolLM2-CoT-360M-GG |  |
| open_llm_leaderboard_v2 | weathermanj/Menda-3b-Optim-100 | weathermanj/Menda-3b-Optim-100 | hf_id | text-generation | 3.086 | other | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | rhysjones/phi-2-orange-v2 | rhysjones/phi-2-orange-v2 | hf_id | text-generation | 2.78 | mit | 2024-03-04 |  | mradermacher/phi-2-orange-v2-GGUF,mradermacher/phi-2-orange-v2-i1-GGUF,tensorblo |  |
| open_llm_leaderboard_v2 | rmdhirr/Gluon-8B | rmdhirr/Gluon-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-14 |  | mradermacher/Gluon-8B-i1-GGUF,mradermacher/Gluon-8B-GGUF,dasChronos1/Gluon-8B-Q8 |  |
| open_llm_leaderboard_v2 | universalml/NepaliGPT-2.0 | universalml/NepaliGPT-2.0 | hf_id | text-generation | 8.03 | mit | 2024-08-19 |  | bakamaru-original/NepaliGPT-2.0-Q4_K_M-GGUF,bakamaru-original/NepaliGPT-2.0-Q8_0 |  |
| open_llm_leaderboard_v2 | rootxhacker/apollo-7B | rootxhacker/apollo-7B | hf_id | text-generation | 7.616 | mit | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | ruizhe1217/sft-s1-qwen-0.5b | ruizhe1217/sft-s1-qwen-0.5b | hf_id | text-generation | 0.494 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | sabersaleh/Llama2-7B-DPO | sabersaleh/Llama2-7B-DPO | hf_id |  | 7.0 | mit | 2024-11-30 |  |  |  |
| open_llm_leaderboard_v2 | trthminh1112/autotrain-llama32-1b-finetune | trthminh1112/autotrain-llama32-1b-finetune | hf_id | text-generation | 1.1 | other | 2024-11-20 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/RedPajama-INCITE-Instruct-3B-v1 | togethercomputer/RedPajama-INCITE-Instruct-3B-v1 | hf_id | text-generation | 3.0 | apache-2.0 | 2023-05-05 |  | Theta-Lev/RedPajama-INCITE-Instruct-3B-v1-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | vicgalle/ConfigurableHermes-7B | vicgalle/ConfigurableHermes-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-02-17 |  | mradermacher/ConfigurableHermes-7B-i1-GGUF,mradermacher/ConfigurableHermes-7B-GG |  |
| open_llm_leaderboard_v2 | vicgalle/Configurable-Yi-1.5-9B-Chat | vicgalle/Configurable-Yi-1.5-9B-Chat | hf_id | text-generation | 8.829 | apache-2.0 | 2024-05-12 |  | mradermacher/Configurable-Yi-1.5-9B-Chat-GGUF |  |
| open_llm_leaderboard_v2 | vicgalle/Configurable-Llama-3.1-8B-Instruct | vicgalle/Configurable-Llama-3.1-8B-Instruct | hf_id | text-generation | 8.03 | apache-2.0 | 2024-07-24 |  | mradermacher/Configurable-Llama-3.1-8B-Instruct-i1-GGUF,mradermacher/Configurabl |  |
| open_llm_leaderboard_v2 | vicgalle/Configurable-Hermes-2-Pro-Llama-3-8B | vicgalle/Configurable-Hermes-2-Pro-Llama-3-8B | hf_id | text-generation | 8.031 | apache-2.0 | 2024-05-02 |  | mradermacher/Configurable-Hermes-2-Pro-Llama-3-8B-GGUF,tensorblock/Configurable- |  |
| open_llm_leaderboard_v2 | EpistemeAI/Athene-codegemma-2-7b-it-alpaca-v1.3 | EpistemeAI/Athene-codegemma-2-7b-it-alpaca-v1.3 | hf_id | text-generation | 8.538 | apache-2.0 | 2024-09-06 |  | mradermacher/Athene-codegemma-2-7b-it-alpaca-v1.3-i1-GGUF,mradermacher/Athene-co |  |
| open_llm_leaderboard_v2 | prithivMLmods/WebMind-7B-v0.1 | prithivMLmods/WebMind-7B-v0.1 | hf_id | text-generation | 7.616 | apache-2.0 | 2025-02-06 |  | mradermacher/WebMind-7B-v0.1-i1-GGUF,mradermacher/WebMind-7B-v0.1-GGUF,csabakecs |  |
| open_llm_leaderboard_v2 | qingy2019/LLaMa_3.2_3B_Catalysts | qingy2024/LLaMa_3.2_3B_Catalysts | hf_id | text-generation | 3.213 | apache-2.0 | 2024-10-19 |  | mradermacher/LLaMa_3.2_3B_Catalysts-GGUF |  |
| open_llm_leaderboard_v2 | vhab10/llama-3-8b-merged-linear | vhab10/llama-3-8b-merged-linear | hf_id | text-generation | 8.249 | mit | 2024-09-26 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0625-Llama3-8B | BAAI/Infinity-Instruct-3M-0625-Llama3-8B | hf_id | text-generation | 8.03 | apache-2.0 | 2024-07-09 |  | mradermacher/Infinity-Instruct-3M-0625-Llama3-8B-i1-GGUF,tensorblock/Infinity-In |  |
| open_llm_leaderboard_v2 | utkmst/chimera-beta-test2-lora-merged | utkmst/chimera-beta-test2-lora-merged | hf_id | text-generation | 8.03 | llama3.1 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | rasyosef/phi-2-instruct-apo | rasyosef/phi-2-instruct-apo | hf_id | text-generation | 2.775 | mit | 2024-09-15 |  |  |  |
| open_llm_leaderboard_v2 | rasyosef/phi-2-instruct-v0.1 | rasyosef/phi-2-instruct-v0.1 | hf_id | text-generation | 2.775 | mit | 2024-08-09 |  | MaziyarPanahi/phi-2-instruct-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Qwen2.5-1B-Instruct | Sakalti/Qwen2.5-1B-Instruct | hf_id | text-generation | 0.988 | apache-2.0 | 2025-01-17 |  | nulledinstance/Qwen2.5-1B-Instruct-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | divyanshukunwar/SASTRI_1_9B | divyanshukunwar/SASTRI_1_9B | hf_id | text-generation | 9.503 | apache-2.0 | 2024-11-20 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/Anemoi-3B | Sakalti/Anemoi-3B | hf_id | text-generation | 3.397 | other | 2025-01-14 |  | mradermacher/Anemoi-3B-i1-GGUF,mradermacher/Anemoi-3B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Llama3.2-3B-Uranus-1 | Sakalti/Llama3.2-3B-Uranus-1 | hf_id | text-generation | 3.213 | llama3.2 | 2025-01-09 |  | mradermacher/Llama3.2-3B-Uranus-1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Neptuno-3B | Sakalti/Neptuno-3B | hf_id | text-generation | 3.397 | other | 2025-01-08 |  | mradermacher/Neptuno-3B-i1-GGUF,mradermacher/Neptuno-3B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Neptuno-Alpha | Sakalti/Neptuno-Alpha | hf_id | text-generation | 3.397 | other | 2025-01-09 |  | mradermacher/Neptuno-Alpha-i1-GGUF,mradermacher/Neptuno-Alpha-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-0.5B | Sakalti/SJT-0.5B | hf_id | text-generation | 0.63 | apache-2.0 | 2025-01-12 |  | mradermacher/SJT-0.5B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-1.5B-Alpha | Sakalti/SJT-1.5B-Alpha | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-18 |  | mradermacher/SJT-1.5B-Alpha-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-1.5B-Alpha-1.1 | Sakalti/SJT-1.5B-Alpha-1.1 | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-18 |  | mradermacher/SJT-1.5B-Alpha-1.1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-1.7B | Sakalti/SJT-1.7B | hf_id | text-generation | 1.684 | apache-2.0 | 2025-01-13 |  | mradermacher/SJT-1.7B-i1-GGUF,mradermacher/SJT-1.7B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-2B | Sakalti/SJT-2B | hf_id | text-generation | 2.614 | gemma | 2025-01-12 |  | mradermacher/SJT-2B-i1-GGUF,mradermacher/SJT-2B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-2B-V1.1 | Sakalti/SJT-2B-V1.1 | hf_id | text-generation | 2.614 | gemma | 2025-02-04 |  | mradermacher/SJT-2B-V1.1-GGUF,mradermacher/SJT-2B-V1.1-i1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-3.7B | Sakalti/SJT-3.7B | hf_id | text-generation | 3.783 | apache-2.0 | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | dwikitheduck/gemma-2-2b-id-instruct | dwikitheduck/gemma-2-2b-id-inst | hf_id |  | 2.0 | gemma | 2024-10-24 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/coolqwen-3b-it | ehristoforu/coolqwen-3b-it | hf_id | text-generation | 3.085 | other | 2025-01-02 |  | mattritchey/coolqwen-3b-it-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/SoRu-0009 | ehristoforu/SoRu-0009 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-11-26 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/HappyLlama1 | ehristoforu/HappyLlama1 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-29 |  | ehristoforu/HappyLlama1-Q2_K-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/Gemma2-9b-it-train6 | ehristoforu/Gemma2-9b-it-train6 | hf_id | text-generation | 9.242 | apache-2.0 | 2024-07-22 |  | mradermacher/Gemma2-9b-it-train6-i1-GGUF,mradermacher/Gemma2-9b-it-train6-GGUF,S |  |
| open_llm_leaderboard_v2 | ehristoforu/Gemma2-9B-it-psy10k-mental_health | ehristoforu/Gemma2-9B-it-psy10k-mental_health | hf_id | text-generation | 9.242 | apache-2.0 | 2024-07-16 |  | mradermacher/Gemma2-9B-it-psy10k-mental_health-i1-GGUF,mradermacher/Gemma2-9B-it |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-4B | Sakalti/SJT-4B | hf_id | text-generation | 3.821 | mit | 2025-01-12 |  | mradermacher/SJT-4B-GGUF |  |
| open_llm_leaderboard_v2 | dwikitheduck/gemma-2-2b-id-inst | dwikitheduck/gemma-2-2b-id-inst | hf_id |  | 2.0 | gemma | 2024-10-24 |  |  |  |
| open_llm_leaderboard_v2 | dwikitheduck/gemma-2-2b-id | dwikitheduck/gemma-2-2b-id-inst | hf_id |  | 2.0 | gemma | 2024-10-24 |  |  |  |
| open_llm_leaderboard_v2 | Rakuten/RakutenAI-7B | Rakuten/RakutenAI-7B | hf_id | text-generation | 7.373 | apache-2.0 | 2024-03-18 |  | mradermacher/RakutenAI-7B-i1-GGUF,mradermacher/RakutenAI-7B-GGUF,tensorblock/Rak |  |
| open_llm_leaderboard_v2 | Rakuten/RakutenAI-7B-chat | Rakuten/RakutenAI-7B-chat | hf_id | text-generation | 7.373 | apache-2.0 | 2024-03-18 |  | mradermacher/RakutenAI-7B-chat-GGUF,mradermacher/RakutenAI-7B-chat-i1-GGUF,DevQu |  |
| open_llm_leaderboard_v2 | Ro-xe/FMixIA-7B-DARE-0 | Ro-xe/FMixIA-7B-DARE-0 | hf_id |  | 7.242 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | Ro-xe/FMixIA-7B-SLERP-27 | Ro-xe/FMixIA-7B-SLERP-27 | hf_id |  | 7.242 | apache-2.0 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | Ro-xe/FMixIA-7B-TIES-1 | Ro-xe/FMixIA-7B-TIES-1 | hf_id |  | 7.242 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | SanjiWatsuki/Kunoichi-DPO-v2-7B | SanjiWatsuki/Kunoichi-DPO-v2-7B | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-01-13 |  | brittlewis12/Kunoichi-DPO-v2-7B-GGUF,Lewdiculous/Kunoichi-DPO-v2-7B-GGUF-Imatrix |  |
| open_llm_leaderboard_v2 | Sakalti/magro-7B | Sakalti/magro-7B | hf_id | text-generation | 7.242 | mit | 2024-12-11 |  | mradermacher/magro-7B-i1-GGUF,mradermacher/magro-7B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/qwen2.5-2.3B | Sakalti/qwen2.5-2.3B | hf_id | text-generation | 2.339 | apache-2.0 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/tara-3.8B | Sakalti/tara-3.8B | hf_id | text-generation | 3.821 | mit | 2025-01-10 |  | mradermacher/tara-3.8B-GGUF |  |
| open_llm_leaderboard_v2 | cognitivecomputations/Dolphin3.0-Llama3.1-8B | dphn/Dolphin3.0-Llama3.1-8B | hf_id |  | 8.03 | llama3.1 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/light-7b-beta | Sakalti/light-7b-beta | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-14 |  | mradermacher/light-7b-beta-GGUF |  |
| open_llm_leaderboard_v2 | cjvt/GaMS-1B | cjvt/GaMS-1B | hf_id | text-generation | 1.54 | apache-2.0 | 2024-09-18 |  |  |  |
| open_llm_leaderboard_v2 | Sao10K/L3-8B-Niitama-v1 | Sao10K/L3-8B-Niitama-v1 | hf_id | text-generation | 8.03 | cc-by-nc-4.0 | 2024-07-07 |  | mradermacher/L3-8B-Niitama-v1-i1-GGUF,mradermacher/L3-8B-Niitama-v1-GGUF,feather |  |
| open_llm_leaderboard_v2 | bunnycore/SmolLM2-1.7B-roleplay-lora | bunnycore/SmolLM2-1.7B-roleplay-lora | hf_id |  | 1.7 | apache-2.0 | 2024-11-15 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-900M | Sakalti/SJT-900M | hf_id | text-generation | 0.899 | apache-2.0 | 2025-01-19 |  | mradermacher/SJT-900M-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/SJTPass-2 | Sakalti/SJTPass-2 | hf_id | text-generation | 0.63 | apache-2.0 | 2025-01-24 |  | mradermacher/SJTPass-2-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Saba1-1.8B | Sakalti/Saba1-1.8B | hf_id | text-generation | 1.777 | apache-2.0 | 2024-12-08 |  | mradermacher/Saba1-1.8B-GGUF,mradermacher/Saba1-1.8B-i1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Saba1.5-1.5B | Sakalti/Saba1.5-1.5B | hf_id | text-generation | 1.544 | apache-2.0 | 2024-09-07 |  | mradermacher/Saba1.5-1.5B-i1-GGUF,mradermacher/Saba1.5-1.5B-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/falcon3-ultraset | ehristoforu/falcon3-ultraset | hf_id | text-generation | 7.456 | apache-2.0 | 2024-12-30 |  | mattritchey/falcon3-ultraset-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Saba2-3B | Sakalti/Saba2-3B | hf_id | text-generation | 3.086 | other | 2025-01-05 |  | mradermacher/Saba2-3B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/Saka-7.2B | Sakalti/Saka-7.2B | hf_id | text-generation | 7.292 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/SakaMoe-3x1.6B-Instruct | Sakalti/SakaMoe-3x1.6B-Instruct | hf_id | text-generation | 1.572 | apache-2.0 | 2024-09-25 |  | mradermacher/SakaMoe-3x1.6B-Instruct-i1-GGUF,mradermacher/SakaMoe-3x1.6B-Instruc |  |
| open_llm_leaderboard_v2 | Sakalti/Tara-3.8B-v1.1 | Sakalti/Tara-3.8B-v1.1 | hf_id | text-generation | 3.821 | mit | 2025-01-10 |  | mradermacher/Tara-3.8B-v1.1-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/light-1.1-3B | Sakalti/light-1.1-3B | hf_id | text-generation | 3.086 | other | 2025-01-07 |  | mradermacher/light-1.1-3B-GGUF |  |
| open_llm_leaderboard_v2 | Sakalti/light-3B | Sakalti/light-3B | hf_id | text-generation | 3.397 | other | 2025-01-06 |  | MaziyarPanahi/light-3B-GGUF,mradermacher/light-3B-GGUF |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_2500 | godlikehhd/alpaca_data_score_max_2500 | hf_id |  | 1.544 | apache-2.0 | 2025-01-13 |  |  |  |
| open_llm_leaderboard_v2 | google/flan-t5-small | google/flan-t5-small | hf_id |  | 0.077 | apache-2.0 | 2022-10-21 |  |  |  |
| open_llm_leaderboard_v2 | google/flan-t5-large | google/flan-t5-large | hf_id |  | 0.783 | apache-2.0 | 2022-10-21 |  |  |  |
| open_llm_leaderboard_v2 | google/flan-t5-base | google/flan-t5-base | hf_id |  | 0.248 | apache-2.0 | 2022-10-21 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_5200 | godlikehhd/alpaca_data_score_max_5200 | hf_id |  | 1.544 | apache-2.0 | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_2600_3B | godlikehhd/alpaca_data_score_max_2600_3B | hf_id |  | 3.086 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_0.7_2600 | godlikehhd/alpaca_data_score_max_0.7_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_0.3_2600 | godlikehhd/alpaca_data_score_max_0.3_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_score_max_0.1_2600 | godlikehhd/alpaca_data_score_max_0.1_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_sampled_ifd_new_5200 | godlikehhd/alpaca_data_sampled_ifd_new_5200 | hf_id |  | 1.544 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_sampled_ifd_5200 | godlikehhd/alpaca_data_sampled_ifd_5200 | hf_id |  | 1.544 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ins_min_5200 | godlikehhd/alpaca_data_ins_min_5200 | hf_id |  | 1.544 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ins_min_2600 | godlikehhd/alpaca_data_ins_min_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ins_max_5200 | godlikehhd/alpaca_data_ins_max_5200 | hf_id |  | 1.544 | apache-2.0 | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | PygmalionAI/pygmalion-6b | PygmalionAI/pygmalion-6b | hf_id | text-generation | 6.0 | creativeml-openrail-m | 2023-01-07 |  |  |  |
| open_llm_leaderboard_v2 | h2oai/h2o-danube-1.8b-chat | h2oai/h2o-danube-1.8b-chat | hf_id | text-generation | 1.831 | apache-2.0 | 2024-01-25 |  | mradermacher/h2o-danube-1.8b-chat-GGUF,mradermacher/h2o-danube-1.8b-chat-i1-GGUF |  |
| open_llm_leaderboard_v2 | Pinkstack/PARM-V1.5-base-QwQ-Qwen-2.5-o1-3B | Pinkstack/PARM-V1.5-base-QwQ-Qwen-2.5-o1-3B | hf_id | text-generation | 3.086 | other | 2024-12-17 |  | mradermacher/PARM-V1.5-QwQ-Qwen-2.5-o1-3B-VLLM-GGUF,Pinkstack/PARM-V2-QwQ-Qwen-2 |  |
| open_llm_leaderboard_v2 | Pinkstack/Superthoughts-lite-1.8B-experimental-o1 | Pinkstack/Superthoughts-lite-1.8B-experimental-o1 | hf_id | text-generation | 1.812 | apache-2.0 | 2025-01-31 |  | Pinkstack/Superthoughts-lite-1.8B-experimental-o1-GGUF |  |
| open_llm_leaderboard_v2 | Pinkstack/Superthoughts-lite-v1 | Pinkstack/Superthoughts-lite-v1 | hf_id | text-generation | 1.711 | apache-2.0 | 2025-02-12 |  | mradermacher/Superthoughts-lite-v1-i1-GGUF,mradermacher/Superthoughts-lite-v1-GG |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ifd_min_2600 | godlikehhd/alpaca_data_ifd_min_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | ewre324/Thinker-Llama-3.2-3B-Instruct-Reasoning | ewre324/ewre324-Thinker-Llama-3.2-3B-Instruct-Reasoning | hf_id |  | 3.213 | llama3.2 | 2025-01-07 |  |  |  |
| open_llm_leaderboard_v2 | experiment-llm/exp-3-q-r | experiment-llm/exp-3-q-r | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-02 |  |  |  |
| open_llm_leaderboard_v2 | ewre324/Thinker-SmolLM2-135M-Instruct-Reasoning | ewre324/ewre324-Thinker-SmolLM2-135M-Instruct-Reasoning | hf_id | text-generation | 0.135 | apache-2.0 | 2025-01-07 |  | mradermacher/Thinker-SmolLM2-135M-Instruct-Reasoning-i1-GGUF,mradermacher/Thinke |  |
| open_llm_leaderboard_v2 | ewre324/Thinker-Qwen2.5-0.5B-Instruct-Reasoning | ewre324/ewre324-Thinker-Qwen2.5-0.5B-Instruct-Reasoning | hf_id |  | 0.494 | apache-2.0 | 2025-01-07 |  |  |  |
| open_llm_leaderboard_v2 | ell44ot/gemma-2b-def | ell44ot/gemma-2b-def | hf_id |  | 2.537 | apache-2.0 | 2024-11-28 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/ruphi-4b | ehristoforu/ruphi-4b | hf_id | text-generation | 3.821 | apache-2.0 | 2025-01-02 |  | ehristoforu/ruphi-4b-Q3_K_S-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/rufalcon3-3b-it | ehristoforu/rufalcon3-3b-it | hf_id | text-generation | 3.228 | apache-2.0 | 2025-01-02 |  | ehristoforu/rufalcon3-3b-it-Q3_K_S-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/qwen2.5-with-lora-think-3b-it | ehristoforu/qwen2.5-with-lora-think-3b-it | hf_id | text-generation | 3.086 | other | 2025-01-10 |  | mradermacher/qwen2.5-with-lora-think-3b-it-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/fd-lora-merged-64x128 | ehristoforu/fd-lora-merged-64x128 | hf_id | text-generation | 1.777 | mit | 2025-02-02 |  | ehristoforu/fd-lora-merged-64x128-Q5_0-GGUF |  |
| open_llm_leaderboard_v2 | ehristoforu/fd-lora-merged-16x32 | ehristoforu/fd-lora-merged-16x32 | hf_id |  | 1.776 | mit | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ifd_max_2600_3B | godlikehhd/alpaca_data_ifd_max_2600_3B | hf_id |  | 3.086 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_ifd_max_2600 | godlikehhd/alpaca_data_ifd_max_2600 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_full_3B | godlikehhd/alpaca_data_full_3B | hf_id |  | 3.086 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | godlikehhd/alpaca_data_full_2 | godlikehhd/alpaca_data_full_2 | hf_id |  | 1.544 | apache-2.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | gaverfraxz/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-TIES | gaverfraxz/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-TIES | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-19 |  | mradermacher/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-TIES-i1-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | gaverfraxz/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-DELLA | gaverfraxz/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-DELLA | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-22 |  | mradermacher/Meta-Llama-3.1-8B-Instruct-HalfAbliterated-DELLA-i1-GGUF,mradermach |  |
| open_llm_leaderboard_v2 | Sharathhebbar24/SSH_355M | Sharathhebbar24/SSH_355M | hf_id | text-generation | 0.355 | apache-2.0 | 2024-02-06 |  | tensorblock/SSH_355M-GGUF |  |
| open_llm_leaderboard_v2 | fhai50032/RolePlayLake-7B | fhai50032/RolePlayLake-7B | hf_id | text-generation | 7.242 | apache-2.0 | 2024-01-29 |  | mradermacher/RolePlayLake-7B-i1-GGUF,mradermacher/RolePlayLake-7B-GGUF,tensorblo |  |
| open_llm_leaderboard_v2 | VIRNECT/llama-3-Korean-8B-r-v-0.1 | VIRNECT/llama-3-Korean-8B-r-v-0.1 | hf_id |  | 8.0 | llama3 | 2024-07-18 |  |  |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-8B-Enigma | ValiantLabs/Llama3.1-8B-Enigma | hf_id | text-generation | 8.03 | llama3.1 | 2024-08-11 |  | mradermacher/Llama3.1-8B-Enigma-GGUF,mradermacher/Llama3.1-8B-Enigma-i1-GGUF,bar |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-8B-Esper2 | ValiantLabs/Llama3.1-8B-Esper2 | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-02 |  | mradermacher/Llama3.1-8B-Esper2-GGUF |  |
| open_llm_leaderboard_v2 | ZHLiu627/zephyr-7b-gemma-rpo-avg | ZHLiu627/zephyr-7b-gemma-rpo-avg | hf_id |  | 8.538 | apache-2.0 | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | akhadangi/Llama3.2.1B.0.1-First | akhadangi/Llama3.2.1B.0.1-L | hf_id | text-generation | 1.236 | llama3.2 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | akhadangi/Llama3.2.1B.BaseFiT | akhadangi/Llama3.2.1B.BaseFiT | hf_id | text-generation | 1.236 | llama3.2 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | akhadangi/Llama3.2.1B.0.1-Last | akhadangi/Llama3.2.1B.0.1-H | hf_id | text-generation | 1.236 | llama3.2 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | akhadangi/Llama3.2.1B.0.01-Last | akhadangi/Llama3.2.1B.0.01-H | hf_id | text-generation | 1.236 | llama3.2 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | akhadangi/Llama3.2.1B.0.01-First | akhadangi/Llama3.2.1B.0.01-L | hf_id | text-generation | 1.236 | llama3.2 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | Unbabel/TowerInstruct-Mistral-7B-v0.2 | Unbabel/TowerInstruct-Mistral-7B-v0.2 | hf_id | translation | 7.242 | cc-by-nc-4.0 | 2024-03-26 |  |  |  |
| open_llm_leaderboard_v2 | ahmeda335/13_outOf_32_pruned_layers_llama3.1-8b | ahmeda335/13_outOf_32_pruned_layers_llama3.1-8b | hf_id | text-generation | 5.195 | apache-2.0 | 2024-10-21 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-7B-it-restore | YOYO-AI/Qwen2.5-7B-it-restore | hf_id | text-generation | 7.613 | apache-2.0 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.2-3B-Enigma | ValiantLabs/Llama3.2-3B-Enigma | hf_id | text-generation | 3.213 | llama3.2 | 2024-09-30 |  | mradermacher/Llama3.2-3B-Enigma-i1-GGUF,mradermacher/Llama3.2-3B-Enigma-GGUF,Maz |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.2-3B-Esper2 | ValiantLabs/Llama3.2-3B-Esper2 | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-03 |  | mradermacher/Llama3.2-3B-Esper2-GGUF,MaziyarPanahi/Llama3.2-3B-Esper2-GGUF |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.2-3B-ShiningValiant2 | ValiantLabs/Llama3.2-3B-ShiningValiant2 | hf_id | text-generation | 3.213 | llama3.2 | 2024-09-27 |  | bartowski/Llama3.2-3B-ShiningValiant2-GGUF,mradermacher/Llama3.2-3B-ShiningValia |  |
| open_llm_leaderboard_v2 | Vikhrmodels/Vikhr-Llama3.1-8B-Instruct-R-21-09-24 | Vikhrmodels/Vikhr-Llama3.1-8B-Instruct-R-21-09-24 | hf_id |  | 8.03 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | Youlln/ECE-PRYMMAL1B-FT-V1 | Youlln/ECE-PRYMMAL1B-FT-V1 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-10-12 |  | mradermacher/ECE-PRYMMAL1B-FT-V1-GGUF |  |
| open_llm_leaderboard_v2 | Wladastic/Mini-Think-Base-1B | Wladastic/Mini-Think-Base-1B | hf_id | text-generation | 1.236 | llama3.2 | 2025-02-18 |  | mradermacher/Mini-Think-Base-1B-GGUF,Novaciano/Victoria-3.2-1B-V4-Mini_Think-GGU |  |
| open_llm_leaderboard_v2 | Yash21/TinyYi-7B-Test | yashmarathe/TinyYi-7B-Test | hf_id | text-generation | 6.061 | apache-2.0 | 2024-01-06 |  | mradermacher/TinyYi-7B-Test-i1-GGUF,mradermacher/TinyYi-7B-Test-GGUF,tensorblock |  |
| open_llm_leaderboard_v2 | Sourjayon/DeepSeek-R1-ForumNXT | Sourjayon/DeepSeek-R1-ForumNXT | hf_id | text-generation | 1.777 | apache-2.0 | 2025-01-31 |  |  |  |
| open_llm_leaderboard_v2 | Spestly/Athena-1-3B | aayanmishra-ml/Athena-1-3B | hf_id | text-generation | 3.086 | other | 2024-12-18 |  | mradermacher/Athena-1-3B-i1-GGUF,mradermacher/Athena-1-3B-GGUF,itlwas/Athena-1-3 |  |
| open_llm_leaderboard_v2 | Spestly/Atlas-Pro-1.5B-Preview | aayanmishra-ml/Athena-R3-1.5B | hf_id | text-generation | 1.777 | mit | 2025-01-27 |  | mradermacher/Atlas-Pro-1.5B-Preview-i1-GGUF,mradermacher/Atlas-Pro-1.5B-Preview- |  |
| open_llm_leaderboard_v2 | asharsha30/LLAMA_Harsha_8_B_ORDP_10k | asharsha30/LLAMA_Harsha_8_B_ORDP_10k | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-01 |  | mradermacher/LLAMA_Harsha_8_B_ORDP_10k-GGUF |  |
| open_llm_leaderboard_v2 | Sourjayon/DeepSeek-R1-8b-Sify | Sourjayon/DeepSeek-R1-8b-Sify | hf_id | text-generation | 8.03 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | appvoid/arco-2-instruct | appvoid/arco-2-instruct | hf_id | text-generation | 0.514 | apache-2.0 | 2024-12-14 |  | appvoid/arco-exp-17-Q8_0-GGUF |  |
| open_llm_leaderboard_v2 | appvoid/arco-2 | appvoid/arco-2 | hf_id | text-generation | 0.514 | apache-2.0 | 2024-09-22 |  | appvoid/arco-2-Q5_K_M-GGUF,appvoid/arco-2-Q6_K-GGUF,appvoid/arco-2-Q4_K_M-GGUF,a |  |
| open_llm_leaderboard_v2 | TheDrummer/Tiger-Gemma-9B-v1 | TheDrummer/Tiger-Gemma-9B-v1 | hf_id | text-generation | 9.242 |  | 2024-07-12 |  | bartowski/Tiger-Gemma-9B-v1-GGUF,mradermacher/Tiger-Gemma-9B-v1-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | TheDrummer/Tiger-Gemma-9B-v2 | TheDrummer/Tiger-Gemma-9B-v2 | hf_id | text-generation | 9.242 |  | 2024-07-16 |  | BasedAGI/Tiger-Gemma-9B-V2-i1-GGUF,bartowski/Tiger-Gemma-9B-v2-GGUF,mradermacher |  |
| open_llm_leaderboard_v2 | TheDrummer/Tiger-Gemma-9B-v3 | TheDrummer/Tiger-Gemma-9B-v3 | hf_id |  | 9.242 |  | 2024-10-04 |  |  |  |
| open_llm_leaderboard_v2 | Sharathhebbar24/chat_gpt2_dpo | Sharathhebbar24/chat_gpt2_dpo | hf_id | text-generation | 0.124 | apache-2.0 | 2024-01-24 |  | tensorblock/chat_gpt2_dpo-GGUF |  |
| open_llm_leaderboard_v2 | bond005/meno-tiny-0.1 | bond005/meno-tiny-0.1 | hf_id | text-generation | 1.544 | apache-2.0 | 2024-11-18 |  | bond005/meno-tiny-0.1-gguf,mradermacher/meno-tiny-0.1-GGUF,itlwas/meno-tiny-0.1- |  |
| open_llm_leaderboard_v2 | Sicarius-Prototyping/Brainy_LLAMA | Sicarius-Prototyping/Brainy_LLAMA | hf_id |  | 8.03 | apache-2.0 | 2024-12-04 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/2B-ad | SicariusSicariiStuff/2B-ad | hf_id |  | 3.204 | gemma | 2024-08-26 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/2B_or_not_2B | SicariusSicariiStuff/2B_or_not_2B | hf_id |  | 2.506 | gemma | 2024-08-11 |  |  |  |
| open_llm_leaderboard_v2 | bhuvneshsaini/merged_model | bhuvneshsaini/merged_model | hf_id | translation | 4.715 | mit | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Impish_Mind_8B | SicariusSicariiStuff/Impish_Mind_8B | hf_id |  | 8.03 | llama3.1 | 2024-12-05 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA | SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA | hf_id |  | 8.03 | llama3.1 | 2024-10-12 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Zion_Alpha | SicariusSicariiStuff/Zion_Alpha | hf_id | text-generation | 7.242 | apache-2.0 | 2024-05-19 |  | mradermacher/Zion_Alpha-i1-GGUF,mradermacher/Zion_Alpha-GGUF |  |
| open_llm_leaderboard_v2 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-epoch3 | SkyOrbis/SKY-Ko-Llama3.2-1B-lora-epoch3 | hf_id |  | 1.236 | llama3 | 2024-12-23 |  |  |  |
| open_llm_leaderboard_v2 | TinyLlama/TinyLlama-1.1B-Chat-v0.1 | TinyLlama/TinyLlama-1.1B-Chat-v0.1 | hf_id | text-generation | 1.1 | apache-2.0 | 2023-09-16 |  | tensorblock/TinyLlama-1.1B-Chat-v0.1-GGUF |  |
| open_llm_leaderboard_v2 | OpenLLM-France/Lucie-7B-Instruct-v1.1 | OpenLLM-France/Lucie-7B-Instruct-v1.1 | hf_id | text-generation | 6.707 | apache-2.0 | 2025-02-13 |  | OpenLLM-France/Lucie-7B-Instruct-v1.1-gguf,mradermacher/Lucie-7B-Instruct-v1.1-G |  |
| open_llm_leaderboard_v2 | KingNish/qwen-1b-continued-v2.1 | KingNish/qwen-1b-continued-v2.1 | hf_id | text-generation | 1.277 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | Josephgflowers/Tinyllama-STEM-Cinder-Agent-v1 | Josephgflowers/Tinyllama-STEM-Cinder-Agent-v1 | hf_id |  | 1.1 | mit | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | Josephgflowers/Tinyllama-r1 | Josephgflowers/Tinyllama-r1 | hf_id |  | 1.1 | llama3.3 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | Kimargin/GPT-NEO-1.3B-wiki | Kimargin/GPT-NEO-1.3B-wiki | hf_id | text-generation | 1.316 | apache-2.0 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | KingNish/Qwen2.5-0.5b-Test-ft | KingNish/Qwen2.5-0.5b-Test-ft | hf_id | text-generation | 0.494 | apache-2.0 | 2024-09-26 |  | mradermacher/Qwen2.5-0.5b-Test-ft-i1-GGUF,tensorblock/Qwen2.5-0.5b-Test-ft-GGUF, |  |
| open_llm_leaderboard_v2 | KingNish/Reasoning-0.5b | KingNish/Reasoning-0.5b | hf_id | text-generation | 0.494 | apache-2.0 | 2024-10-05 |  | bartowski/Reasoning-0.5b-GGUF,mradermacher/Reasoning-0.5b-GGUF,tensorblock/Reaso |  |
| open_llm_leaderboard_v2 | KingNish/Reasoning-Llama-3b-v0.1 | KingNish/Reasoning-Llama-3b-v0.1 | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-10 |  | mradermacher/Reasoning-Llama-3b-v0.1-GGUF,DevQuasar-4/KingNish.Reasoning-Llama-3 |  |
| open_llm_leaderboard_v2 | KingNish/qwen-1b-continued | KingNish/qwen-1b-continued | hf_id | text-generation | 1.277 | apache-2.0 | 2025-03-07 |  | mradermacher/qwen-1b-continued-GGUF |  |
| open_llm_leaderboard_v2 | KingNish/qwen-1b-continued-v2 | KingNish/qwen-1b-continued-v2 | hf_id | text-generation | 1.277 | apache-2.0 | 2025-03-07 |  | mradermacher/qwen-1b-continued-v2-GGUF |  |
| open_llm_leaderboard_v2 | Josephgflowers/TinyLlama_v1.1_math_code-world-test-1 | Josephgflowers/TinyLlama_v1.1_math_code-world-test-1 | hf_id | text-generation | 1.1 | mit | 2024-06-23 |  |  |  |
| open_llm_leaderboard_v2 | KingNish/qwen-1b-continued-v2.2 | KingNish/qwen-1b-continued-v2.2 | hf_id | text-generation | 1.277 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralExperiment-7b-MagicCoder-v7.5 | Kukedlc/NeuralExperiment-7b-MagicCoder-v7.5 | hf_id | text-generation | 7.242 | apache-2.0 | 2024-03-07 |  | mradermacher/NeuralExperiment-7b-MagicCoder-v7.5-i1-GGUF,mradermacher/NeuralExpe |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralLLaMa-3-8b-DT-v0.1 | Kukedlc/NeuralLLaMa-3-8b-DT-v0.1 | hf_id | text-generation | 8.03 | other | 2024-05-11 |  | mradermacher/NeuralLLaMa-3-8b-DT-v0.1-i1-GGUF,mradermacher/NeuralLLaMa-3-8b-DT-v |  |
| open_llm_leaderboard_v2 | Kukedlc/NeuralLLaMa-3-8b-ORPO-v0.3 | Kukedlc/NeuralLLaMa-3-8b-ORPO-v0.3 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-05-14 |  | mradermacher/NeuralLLaMa-3-8b-ORPO-v0.3-i1-GGUF,mradermacher/NeuralLLaMa-3-8b-OR |  |
| open_llm_leaderboard_v2 | Kukedlc/Qwen-2.5-7b-Spanish-o1-CoT | Kukedlc/Qwen-2.5-7b-Spanish-o1-CoT | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-03 |  | mradermacher/Qwen-2.5-7b-Spanish-o1-CoT-GGUF |  |
| open_llm_leaderboard_v2 | LEESM/llama-2-7b-hf-lora-oki100p | leesm/llama-2-7b-hf-lora-oki100p | hf_id | text-generation | 6.738 | mit | 2024-07-17 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN-Llama3.1-Abliterated-SLERP-V4 | netcat420/MFANN-Llama3.1-Abliterated-SLERP-V4 | hf_id |  | 8.03 | apache-2.0 | 2024-11-08 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.22 | netcat420/MFANN3bv0.22 | hf_id | text-generation | 2.78 | mit | 2024-10-25 |  | mradermacher/MFANN3bv0.22-GGUF,netcat420/MFANN3bv0.22-Q5_K_M-GGUF,netcat420/MFAN |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.21 | netcat420/MFANN3bv0.21 | hf_id | text-generation | 2.78 | mit | 2024-09-23 |  | mradermacher/MFANN3bv0.21-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.20 | netcat420/MFANN3bv0.20 | hf_id | text-generation | 2.78 | mit | 2024-08-29 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.18 | netcat420/MFANN3bv0.18 | hf_id | text-generation | 2.78 | mit | 2024-07-25 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.15 | netcat420/MFANN3bv0.15 | hf_id | text-generation | 2.78 | mit | 2024-07-04 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3b | netcat420/MFANN3b | hf_id | text-generation | 2.78 | mit | 2024-12-13 |  | netcat420/MFANN3b-Q5_K_M-GGUF,netcat420/MFANN3b-Q4_K_S-GGUF,netcat420/MFANN3b-Q4 |  |
| open_llm_leaderboard_v2 | netcat420/MFANN-llama3.1-abliterated-SLERP-v3.1 | netcat420/MFANN-llama3.1-abliterated-SLERP-v3.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-08 |  | mradermacher/MFANN-llama3.1-abliterated-SLERP-v3.1-i1-GGUF,mradermacher/MFANN-ll |  |
| open_llm_leaderboard_v2 | netcat420/MFANN-llama3.1-abliterated-SLERP-v3 | netcat420/MFANN-llama3.1-abliterated-SLERP-v3 | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-07 |  | mradermacher/MFANN-llama3.1-abliterated-SLERP-v3-i1-GGUF,mradermacher/MFANN-llam |  |
| open_llm_leaderboard_v2 | LEESM/llama-2-7b-hf-lora-oki10p | leesm/llama-2-7b-hf-lora-oki10p | hf_id | text-generation | 6.738 | mit | 2024-04-03 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANN-Llama3.1-Abliterated-SLERP-TIES-V2 | netcat420/MFANN-Llama3.1-Abliterated-SLERP-TIES-V2 | hf_id |  | 8.03 | apache-2.0 | 2024-11-08 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/Llama3.1-MFANN-8b | netcat420/Llama3.1-MFANN-8b | hf_id | text-generation | 8.03 | llama3.1 | 2024-12-23 |  | mradermacher/Llama3.1-MFANN-8b-GGUF,mradermacher/Llama3.1-MFANN-8b-i1-GGUF,netca |  |
| open_llm_leaderboard_v2 | necva/IE-cont-Llama3.1-8B | necva/IE-cont-Llama3.1-8B | hf_id |  | 8.03 | mit | 2025-03-05 |  |  |  |
| open_llm_leaderboard_v2 | Josephgflowers/Cinder-Phi-2-V1-F16-gguf | Josephgflowers/Cinder-Phi-2-V1-F16-gguf | hf_id | text-generation | 2.78 | mit | 2024-02-25 |  |  |  |
| open_llm_leaderboard_v2 | Josephgflowers/Differential-Attention-Liquid-Metal-Tinyllama | Josephgflowers/Differential-Attention-Liquid-Metal-Tinyllama | hf_id |  | 1.1 | mit | 2024-11-05 |  |  |  |
| open_llm_leaderboard_v2 | Josephgflowers/TinyLlama-Cinder-Agent-v1 | Josephgflowers/TinyLlama-Cinder-Agent-v1 | hf_id | text-generation | 1.1 | mit | 2024-05-21 |  | mradermacher/TinyLlama-Cinder-Agent-v1-i1-GGUF,mradermacher/TinyLlama-Cinder-Age |  |
| open_llm_leaderboard_v2 | Josephgflowers/TinyLlama-v1.1-Cinders-World | Josephgflowers/TinyLlama-v1.1-Cinders-World | hf_id |  | 1.1 | mit | 2024-10-12 |  |  |  |
| open_llm_leaderboard_v2 | LeroyDyer/SpydazWeb_AI_CyberTron_Ultra_7b | LeroyDyer/SpydazWeb_AI_CyberTron_Ultra_7b | hf_id | text-generation | 7.242 | apache-2.0 | 2024-04-14 |  | mradermacher/Mixtral_AI_CyberTron_Ultra-GGUF,mradermacher/SpydazWeb_AI_CyberTron |  |
| open_llm_leaderboard_v2 | mlabonne/NeuralBeagle14-7B | mlabonne/NeuralBeagle14-7B | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-01-15 |  | TheBloke/NeuralBeagle14-7B-GGUF,Dzluck/NeuralBeagle14-7B-GGUF,mradermacher/Neura |  |
| open_llm_leaderboard_v2 | Locutusque/TinyMistral-248M-v2.5 | Locutusque/TinyMistral-248M-v2.5 | hf_id | text-generation | 0.248 | apache-2.0 | 2024-01-24 |  | mradermacher/TinyMistral-248M-v2.5-i1-GGUF,mradermacher/TinyMistral-248M-v2.5-GG |  |
| open_llm_leaderboard_v2 | LEESM/llama-3-Korean-Bllossom-8B-trexlab-oki10p | leesm/llama-3-Korean-Bllossom-8B-trexlab-oki10p | hf_id | text-generation | 8.03 | mit | 2024-07-22 |  |  |  |
| open_llm_leaderboard_v2 | monsterapi/gemma-2-2b-LoRA-MonsterInstruct | monsterapi/gemma-2-2b-LoRA-MonsterInstruct | hf_id | text-generation | 2.614 | gemma | 2024-08-03 |  | mradermacher/gemma-2-2b-LoRA-MonsterInstruct-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv0.24 | netcat420/MFANN3bv0.24 | hf_id | text-generation | 2.78 | mit | 2024-11-21 |  | mradermacher/MFANN3bv0.24-i1-GGUF,mradermacher/MFANN3bv0.24-GGUF,netcat420/MFANN |  |
| open_llm_leaderboard_v2 | LeroyDyer/LCARS_AI_StarTrek_Computer | LeroyDyer/LCARS_AI_StarTrek_Computer | hf_id | text-generation | 7.242 | mit | 2024-05-11 |  | mradermacher/LCARS_AI_StarTrek_Computer-i1-GGUF,mradermacher/LCARS_AI_StarTrek_C |  |
| open_llm_leaderboard_v2 | LeroyDyer/LCARS_TOP_SCORE | LeroyDyer/LCARS_TOP_SCORE | hf_id | text-generation | 7.242 | openrail | 2024-03-30 |  | Stark2008/LCARS_TOP_SCORE-Q6_K-GGUF |  |
| open_llm_leaderboard_v2 | mlx-community/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1-float32 | mlx-community/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1-float32 | hf_id | text-generation | 0.494 | apache-2.0 | 2024-11-17 |  | tensorblock/Josiefied-Qwen2.5-0.5B-Instruct-abliterated-v1-float32-GGUF |  |
| open_llm_leaderboard_v2 | mlabonne/phixtral-2x2_8 | mlabonne/phixtral-2x2_8 | hf_id | text-generation | 4.458 | mit | 2024-01-07 |  |  |  |
| open_llm_leaderboard_v2 | mlabonne/OrpoLlama-3-8B | mlabonne/OrpoLlama-3-8B | hf_id | text-generation | 8.03 | other | 2024-04-18 |  | mradermacher/OrpoLlama-3-8B-i1-GGUF,QuantFactory/OrpoLlama-3-8B-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | LeroyDyer/Mixtral_AI_SwahiliTron_7b | LeroyDyer/SpydazWeb_AI_Swahili_Project | hf_id | text-generation | 7.242 | mit | 2024-04-10 |  | mradermacher/SpydazWeb_AI_Swahili_Project-i1-GGUF,mradermacher/SpydazWeb_AI_Swah |  |
| open_llm_leaderboard_v2 | oopere/pruned60-llama-1b | oopere/pruned60-llama-3.2-1B | hf_id | text-generation | 0.753 | llama3.2 | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned40-llama-3.2-3b | oopere/pruned40-llama-3.2-3b | hf_id | text-generation | 2.367 | llama3.2 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned40-llama-1b | oopere/Llama-3.2-1B-pruned-40pct | hf_id | text-generation | 0.914 | llama3.2 | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned20-llama-3.2-3b | oopere/pruned20-llama-3.2-3b | hf_id | text-generation | 2.79 | llama3.2 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned20-llama-1b | oopere/Llama-3.2-1B-pruned-20pct | hf_id | text-generation | 1.075 | llama3.2 | 2024-11-16 |  | tinyopsec/Llama-3.2-1B-pruned-20pct-GGUF |  |
| open_llm_leaderboard_v2 | oopere/pruned10-llama-3.2-3B | oopere/pruned10-llama-3.2-3B | hf_id | text-generation | 3.001 | llama3.2 | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | oopere/pruned60-llama-3.2-3b | oopere/pruned60-llama-3.2-3b | hf_id | text-generation | 1.944 | llama3.2 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/wide_3b_sft_stage1.2-ss1-expert_how-to | ontocord/wide_3b_sft_stage1.2-ss1-expert_how-to | hf_id | text-generation | 3.759 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/wide_3b_sft_stage1.2-ss1-expert_fictional_lyrical | ontocord/wide_3b_sft_stage1.2-ss1-expert_fictional_lyrical | hf_id |  | 3.759 |  | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/starcoder2_3b-AutoRedteam | ontocord/starcoder2_3b-AutoRedteam | hf_id |  | 3.181 | bigscience-openrail-m | 2025-01-16 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/RedPajama3b_v1-autoredteam_helpfulness-train | ontocord/RedPajama3b_v1-autoredteam_helpfulness-train | hf_id |  | 2.776 | apache-2.0 | 2025-01-26 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/RedPajama-3B-v1-AutoRedteam-Harmless-only | ontocord/RedPajama-3B-v1-AutoRedteam-Harmless-only | hf_id |  | 2.776 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | ontocord/Llama_3.2_1b-autoredteam_helpfulness-train | ontocord/Llama_3.2_1b-autoredteam_helpfulness-train | hf_id |  | 1.498 | llama3.2 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | occiglot/occiglot-7b-es-en-instruct | occiglot/occiglot-7b-es-en-instruct | hf_id | text-generation | 7.242 | apache-2.0 | 2024-03-05 |  | mradermacher/occiglot-7b-es-en-instruct-i1-GGUF,tensorblock/occiglot-7b-es-en-in |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/josie-3b-v6.0 | Goekdeniz-Guelmez/josie-3b-v6.0 | hf_id | text-generation | 3.086 | apache-2.0 | 2024-12-29 |  | mradermacher/josie-3b-v6.0-GGUF,Goekdeniz-Guelmez/josie-3b-v6.0-Q5_K_M-GGUF |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/josie-7b-v6.0 | Goekdeniz-Guelmez/josie-7b-v6.0 | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-29 |  | mradermacher/josie-7b-v6.0-GGUF,Goekdeniz-Guelmez/josie-7b-v6.0-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | Hastagaras/L3.2-JametMini-3B-MK.III | Hastagaras/L3.2-JametMini-3B-MK.III | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-12 |  | mradermacher/L3.2-JametMini-3B-MK.III-GGUF,mradermacher/L3.2-JametMini-3B-MK.III |  |
| open_llm_leaderboard_v2 | Hastagaras/Llama-3.1-Jamet-8B-MK.I | Hastagaras/Llama-3.1-Jamet-8B-MK.I | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-18 |  | mradermacher/Llama-3.1-Jamet-8B-MK.I-i1-GGUF,mradermacher/Llama-3.1-Jamet-8B-MK. |  |
| open_llm_leaderboard_v2 | ozone-research/Chirp-01 | ozone-research/Chirp-01 | hf_id |  | 3.086 | other | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/OpenMath2-Llama3.1-8B | nvidia/OpenMath2-Llama3.1-8B | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-30 |  | mradermacher/OpenMath2-Llama3.1-8B-i1-GGUF,mradermacher/OpenMath2-Llama3.1-8B-GG |  |
| open_llm_leaderboard_v2 | open-thoughts/OpenThinker-7B | open-thoughts/OpenThinker-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-28 |  | bartowski/OpenThinker-7B-GGUF,mradermacher/OpenThinker-7B-i1-GGUF,DevQuasar-8/op |  |
| open_llm_leaderboard_v2 | open-atlas/Atlas-Flash-7B-Preview | aayanmishra-ml/Atlas-Flash-7B-Preview | hf_id | text-generation | 7.616 | mit | 2025-01-26 |  |  |  |
| open_llm_leaderboard_v2 | open-atlas/Atlas-Flash-1.5B-Preview | aayanmishra-ml/Atlas-Flash-1.5B-Preview | hf_id | text-generation | 1.777 | mit | 2025-01-26 |  | tinyopsec/Atlas-Flash-1.5B-Preview-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.24 | netcat420/MFANNv0.24 | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-07 |  | mradermacher/MFANNv0.24-i1-GGUF,mradermacher/MFANNv0.24-GGUF,netcat420/MFANNv0.2 |  |
| open_llm_leaderboard_v2 | Jacoby746/Proto-Harpy-Spark-v0.1-7B | Jacoby746/Proto-Harpy-Spark-v0.1-7B | hf_id |  | 7.242 | apache-2.0 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/qwen2.5-MFANN-7b-SLERP-V1.2 | netcat420/qwen2.5-MFANN-7b-SLERP-V1.2 | hf_id |  | 7.616 | apache-2.0 | 2025-02-09 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN | netcat420/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN | hf_id | text-generation | 7.616 | apache-2.0 | 2024-12-31 |  | mradermacher/Qwen2.5-Coder-Scholar-7B-Abliterated-MFANN-i1-GGUF,netcat420/Qwen2. |  |
| open_llm_leaderboard_v2 | netcat420/Qwen2.5-7b-MFANN-slerp | netcat420/Qwen2.5-7b-MFANNv1.1 | hf_id | text-generation | 7.616 | mit | 2025-01-25 |  | mradermacher/Qwen2.5-7b-MFANNv1.1-i1-GGUF,mradermacher/Qwen2.5-7b-MFANNv1.1-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/Qwen2.5-7B-nerd-uncensored-v0.9-MFANN | netcat420/Qwen2.5-7B-nerd-uncensored-v0.9-MFANN | hf_id | text-generation | 7.616 | apache-2.0 | 2025-01-02 |  | mradermacher/Qwen2.5-7B-nerd-uncensored-v0.9-MFANN-i1-GGUF,netcat420/Qwen2.5-7B- |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.25 | netcat420/MFANNv0.25 | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-25 |  | mradermacher/MFANNv0.25-i1-GGUF,mradermacher/MFANNv0.25-GGUF,netcat420/MFANNv0.2 |  |
| open_llm_leaderboard_v2 | nidum/Nidum-Limitless-Gemma-2B | lemuralabs/Gemma-2B-Uncensored | hf_id | text-generation | 2.506 | gemma | 2024-08-02 |  | mradermacher/Nidum-Gemma-2B-Uncensored-GGUF,mradermacher/Gemma-2B-Uncensored-GGU |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.23 | netcat420/MFANNv0.23 | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-27 |  | mradermacher/MFANNv0.23-GGUF,netcat420/MFANNv0.23-Q8_0-GGUF,netcat420/MFANNv0.23 |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.22.1 | netcat420/MFANNv0.22.1 | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-04 |  | mradermacher/MFANNv0.22.1-i1-GGUF,mradermacher/MFANNv0.22.1-GGUF,netcat420/MFANN |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.21 | netcat420/MFANNv0.21 | hf_id | text-generation | 8.03 | llama3 | 2024-08-31 |  | mradermacher/MFANNv0.21-GGUF,netcat420/MFANNv0.21-Q4_K_M-GGUF,netcat420/MFANNv0. |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.20 | netcat420/MFANNv0.20 | hf_id | text-generation | 8.03 | llama3.1 | 2024-08-07 |  |  |  |
| open_llm_leaderboard_v2 | netcat420/MFANNv0.19 | netcat420/MFANNv0.19 | hf_id | text-generation | 8.03 | llama3.1 | 2024-07-27 |  | mradermacher/MFANNv0.19-GGUF,netcat420/MFANNv0.19-Q4_K_M-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv1.4 | netcat420/MFANN3bv1.4 | hf_id | text-generation | 2.78 | mit | 2025-02-06 |  | mradermacher/MFANN3bv1.4-i1-GGUF,mradermacher/MFANN3bv1.4-GGUF |  |
| open_llm_leaderboard_v2 | netcat420/MFANN3bv1.2 | netcat420/MFANN3bv1.2 | hf_id | text-generation | 2.775 | mit | 2025-01-21 |  | netcat420/MFANN3bv1.2-Q4_K_M-GGUF,netcat420/MFANN3bv1.2-Q6_K-GGUF,netcat420/MFAN |  |
| open_llm_leaderboard_v2 | Intel/neural-chat-7b-v3-2 | Intel/neural-chat-7b-v3-2 | hf_id | text-generation | 7.0 | apache-2.0 | 2023-11-21 |  | TheBloke/neural-chat-7B-v3-2-GGUF,mradermacher/neural-chat-7b-v3-2-i1-GGUF,mrade |  |
| open_llm_leaderboard_v2 | IlyaGusev/gemma-2-2b-it-abliterated | IlyaGusev/gemma-2-2b-it-abliterated | hf_id | text-generation | 2.614 | gemma | 2024-07-31 |  | bartowski/gemma-2-2b-it-abliterated-GGUF,mradermacher/gemma-2-2b-it-abliterated- |  |
| open_llm_leaderboard_v2 | IlyaGusev/gemma-2-9b-it-abliterated | IlyaGusev/gemma-2-9b-it-abliterated | hf_id | text-generation | 9.242 | gemma | 2024-07-13 |  | bartowski/gemma-2-9b-it-abliterated-GGUF,BasedAGI/Gemma-2-9B-IT-Abliterated-i1-G |  |
| open_llm_leaderboard_v2 | Infinirc/Infinirc-Llama3-8B-2G-Release-v1.0 | Infinirc/Infinirc-Llama3-8B-2G-Release-v1.0 | hf_id | text-generation | 8.03 | llama3 | 2024-06-26 |  | mradermacher/Infinirc-Llama3-8B-2G-Release-v1.0-GGUF,tensorblock/Infinirc-Llama3 |  |
| open_llm_leaderboard_v2 | Intel/neural-chat-7b-v3 | INC4AI/neural-chat-7b-v3 | hf_id | text-generation | 7.242 | apache-2.0 | 2023-10-25 |  | mradermacher/neural-chat-7b-v3-GGUF |  |
| open_llm_leaderboard_v2 | Intel/neural-chat-7b-v3-1 | Intel/neural-chat-7b-v3-1 | hf_id | text-generation | 7.242 | apache-2.0 | 2023-11-14 |  | TheBloke/neural-chat-7B-v3-1-GGUF,mradermacher/neural-chat-7b-v3-1-GGUF,second-s |  |
| open_llm_leaderboard_v2 | Invalid-Null/PeiYangMe-0.5 | Invalid-Null/PeiYangMe-0.5 | hf_id | text-generation | 6.061 | apache-2.0 | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | Invalid-Null/PeiYangMe-0.7 | Invalid-Null/PeiYangMe-0.7 | hf_id | text-generation | 6.061 | apache-2.0 | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | internlm/internlm2-7b | internlm/internlm2-7b | hf_id | text-generation | 7.0 | other | 2024-01-12 |  | mradermacher/internlm2-7b-i1-GGUF,mradermacher/internlm2-7b-GGUF |  |
| open_llm_leaderboard_v2 | jayasuryajsk/Qwen2.5-3B-reasoner | jayasuryajsk/Qwen2.5-3B-reasoner | hf_id | text-generation | 3.086 | apache-2.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | jaredjoss/pythia-410m-roberta-lr_8e7-kl_01-steps_12000-rlhf-model | jaredjoss/pythia-410m-roberta-lr_8e7-kl_01-steps_12000-rlhf-model | hf_id | text-generation | 0.407 | mit | 2024-04-23 |  |  |  |
| open_llm_leaderboard_v2 | irahulpandey/mistralai-7B-slerp-v0.1 | irahulpandey/mistralai-7B-slerp-v0.1 | hf_id |  | 7.242 | apache-2.0 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | inumulaisk/eval_model | inumulaisk/eval_model | hf_id | text-generation | 1.777 | apache-2.0 | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | instruction-pretrain/InstructLM-500M | instruction-pretrain/InstructLM-500M | hf_id | text-generation | 0.568 | apache-2.0 | 2024-06-18 |  | mradermacher/InstructLM-500M-i1-GGUF,QuantFactory/InstructLM-500M-GGUF,tensorblo |  |
| open_llm_leaderboard_v2 | insightfactory/Llama-3.2-3B-Instruct-unsloth-bnb-4bitlora_model | insightfactory/Llama-3.2-3B-Instruct-unsloth-bnb-4bitlora_model | hf_id |  | 3.0 | apache-2.0 | 2025-02-19 |  |  |  |
| open_llm_leaderboard_v2 | icefog72/IceSakeV8RP-7b | icefog72/IceSakeV8RP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-06-26 |  | mradermacher/IceSakeV8RP-7b-i1-GGUF,mradermacher/IceSakeV8RP-7b-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/IceSakeRP-7b | icefog72/IceSakeRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-07-07 |  | mradermacher/IceSakeRP-7b-i1-GGUF,mradermacher/IceSakeRP-7b-GGUF |  |
| open_llm_leaderboard_v2 | icefog72/IceLemonTeaRP-32k-7b | icefog72/IceLemonTeaRP-32k-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-04-03 |  | mradermacher/IceLemonTeaRP-32k-7b-GGUF,featherless-ai-quants/icefog72-IceLemonTe |  |
| open_llm_leaderboard_v2 | NotASI/FineTome-Llama3.2-1B-0929 | NotASI/FineTome-Llama3.2-1B-0929 | hf_id | text-generation | 1.236 | llama3.2 | 2024-09-29 |  | mradermacher/FineTome-Llama3.2-1B-0929-i1-GGUF,mradermacher/FineTome-Llama3.2-1B |  |
| open_llm_leaderboard_v2 | NYTK/PULI-GPTrio | NYTK/PULI-GPTrio | hf_id | text-generation | 7.673 | cc-by-nc-4.0 | 2023-06-08 |  |  |  |
| open_llm_leaderboard_v2 | NTQAI/NxMobileLM-1.5B-SFT | NTQAI/NxMobileLM-1.5B-SFT | hf_id | text-generation | 1.544 | mit | 2025-01-15 |  | mradermacher/NxMobileLM-1.5B-SFT-GGUF,NikolayKozloff/NxMobileLM-1.5B-SFT-Q8_0-GG |  |
| open_llm_leaderboard_v2 | icefog72/IceCoffeeRP-7b | icefog72/IceCoffeeRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-04-26 |  | mradermacher/IceCoffeeRP-7b-i1-GGUF,mradermacher/IceCoffeeRP-7b-GGUF |  |
| open_llm_leaderboard_v2 | NYTK/PULI-LlumiX-32K | NYTK/PULI-LlumiX-32K | hf_id | text-generation | 6.738 | llama2 | 2024-03-12 |  | mradermacher/PULI-LlumiX-32K-i1-GGUF,mradermacher/PULI-LlumiX-32K-GGUF,tensorblo |  |
| open_llm_leaderboard_v2 | NbAiLab/nb-llama-3.1-8B-sft | NbAiLab/nb-llama-3.1-8B-sft | hf_id | text-generation | 8.03 | llama3.1 | 2024-11-25 |  | mradermacher/nb-llama-3.1-8B-sft-GGUF |  |
| open_llm_leaderboard_v2 | Nekochu/Llama-3.1-8B-German-ORPO | Nekochu/Llama-3.1-8B-German-ORPO | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-13 |  |  |  |
| open_llm_leaderboard_v2 | Nekochu/Luminia-8B-RP | Nekochu/Luminia-8B-RP | hf_id |  | 8.03 | apache-2.0 | 2024-09-13 |  |  |  |
| open_llm_leaderboard_v2 | jlzhou/Qwen2.5-3B-Infinity-Instruct-0625 | jlzhou/Qwen2.5-3B-Infinity-Instruct-0625 | hf_id | text-generation | 3.086 | other | 2025-01-21 |  | mradermacher/Qwen2.5-3B-Infinity-Instruct-0625-GGUF,jeiku/Qwen2.5-3B-Infinity-In |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_v3 | iFaz/llama32_3B_en_emo_v3 | hf_id |  | 1.848 | apache-2.0 | 2025-02-28 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_v2 | iFaz/llama32_3B_en_emo_v2 | hf_id | text-generation | 3.301 | apache-2.0 | 2024-12-25 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_5000_stp | iFaz/llama32_3B_en_emo_5000_stp | hf_id | text-generation | 3.301 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_300_stp | iFaz/llama32_3B_en_emo_300_stp | hf_id | text-generation | 3.301 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_2000_stp | iFaz/llama32_3B_en_emo_2000_stp | hf_id | text-generation | 3.301 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_3B_en_emo_1000_stp | iFaz/llama32_3B_en_emo_1000_stp | hf_id | text-generation | 3.301 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | iFaz/llama32_1B_en_emo_v1 | iFaz/llama32_1B_en_emo_v1 | hf_id | text-generation | 1.266 | apache-2.0 | 2024-12-25 |  |  |  |
| open_llm_leaderboard_v2 | icefog72/IceCocoaRP-7b | icefog72/IceCocoaRP-7b | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-06-07 |  | mradermacher/IceCocoaRP-7b-GGUF,mradermacher/IceCocoaRP-7b-i1-GGUF |  |
| open_llm_leaderboard_v2 | NotASI/FineTome-Llama3.2-3B-1002 | NotASI/FineTome-Llama3.2-3B-1002 | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-04 |  | mradermacher/FineTome-Llama3.2-3B-1002-i1-GGUF,mradermacher/FineTome-Llama3.2-3B |  |
| open_llm_leaderboard_v2 | NotASI/FineTome-v1.5-Llama3.2-1B-1007 | NotASI/FineTome-v1.5-Llama3.2-1B-1007 | hf_id | text-generation | 1.236 | llama3.2 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | NotASI/FineTome-v1.5-Llama3.2-3B-1007 | NotASI/FineTome-v1.5-Llama3.2-3B-1007 | hf_id | text-generation | 3.213 | llama3.2 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | icefog72/Ice0.34n-14.11-RP | icefog72/Ice0.34n-14.11-RP | hf_id | text-generation | 7.242 | cc-by-nc-4.0 | 2024-11-14 |  | mradermacher/Ice0.34n-14.11-RP-i1-GGUF,mradermacher/Ice0.34n-14.11-RP-GGUF |  |
| open_llm_leaderboard_v2 | OEvortex/HelpingAI-3B-reloaded | HelpingAI/HelpingAI2-3B | hf_id | text-generation | 2.81 | other | 2024-10-31 |  | mradermacher/HelpingAI2-3B-GGUF,mradermacher/HelpingAI2-3B-i1-GGUF,mattritchey/H |  |
| open_llm_leaderboard_v2 | OEvortex/HelpingAI2-9B | HelpingAI/HelpingAI2-9B | hf_id | text-generation | 8.903 | other | 2024-08-16 |  | bartowski/HelpingAI2-9B-GGUF,mradermacher/HelpingAI2-9B-i1-GGUF,mradermacher/Hel |  |
| open_llm_leaderboard_v2 | macadeliccc/Samantha-Qwen-2-7B | macadeliccc/Samantha-Qwen-2-7B | hf_id | text-generation | 7.616 | apache-2.0 | 2024-06-15 |  | mradermacher/Samantha-Qwen2-7B-i1-GGUF,mradermacher/Samantha-Qwen-2-7B-i1-GGUF,m |  |
| open_llm_leaderboard_v2 | Marsouuu/general3Bv2-ECE-PRYMMAL-Martial | Marsouuu/general7Bv2-ECE-PRYMMAL-Martial | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-06 |  | mradermacher/general7Bv2-ECE-PRYMMAL-Martial-GGUF |  |
| open_llm_leaderboard_v2 | Marsouuu/lareneg3Bv2-ECE-PRYMMAL-Martial | Marsouuu/lareneg3Bv2-ECE-PRYMMAL-Martial | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | lmsys/vicuna-7b-v1.3 | lmsys/vicuna-7b-v1.3 | hf_id | text-generation | 7.0 |  | 2023-06-18 |  | mradermacher/vicuna-7b-v1.3-i1-GGUF,mradermacher/vicuna-7b-v1.3-GGUF,crohan009/v |  |
| open_llm_leaderboard_v2 | lesubra/merge-test | lesubra/ECE_GRENELLE_3B | hf_id |  | 3.821 | apache-2.0 | 2024-09-27 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-PRYMMAL-3B-SLERP_2-V2 | lesubra/ECE-PRYMMAL-3B-SLERP_2-V2 | hf_id |  | 3.821 | apache-2.0 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-PRYMMAL-3B-SLERP_2-V1 | lesubra/ECE-PRYMMAL-3B-SLERP_2-V1 | hf_id |  | 3.821 | apache-2.0 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-PRYMMAL-3B-SLERP-V2 | lesubra/ECE-PRYMMAL-3B-SLERP-V2 | hf_id |  | 3.821 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-PRYMMAL-3B-SLERP-V1 | lesubra/ECE-PRYMMAL-3B-SLERP-V1 | hf_id |  | 3.821 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | MagusCorp/grpo_lora_enem_llama3_7b | MagusCorp/grpo_lora_enem_llama3_7b | hf_id | text-generation | 8.03 | apache-2.0 | 2025-02-11 |  |  |  |
| open_llm_leaderboard_v2 | ManoloPueblo/LLM_MERGE_CC3 | ManoloPueblo/LLM_MERGE_CC3 | hf_id |  | 7.242 | apache-2.0 | 2024-11-10 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-llama-3_1_instruct-v0.6.0 | NAPS-ai/naps-llama-3_1_instruct-v0.6.0 | hf_id |  | 8.03 | apache-2.0 | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | keeeeenw/MicroLlama | keeeeenw/MicroLlama | hf_id | text-generation | 0.305 | apache-2.0 | 2024-03-29 |  | mradermacher/MicroLlama-GGUF,Felladrin/gguf-MicroLlama,tensorblock/MicroLlama-GG |  |
| open_llm_leaderboard_v2 | kayfour/T3Q-Qwen2.5-7B-it-KOR-Safe | kayfour/T3Q-Qwen2.5-7B-it-KOR-Safe | hf_id |  | 7.616 | apache-2.0 | 2024-11-11 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-llama-3_1-8b-instruct-v0.3 | NAPS-ai/naps-llama-3_1-8b-instruct-v0.3 | hf_id |  | 8.03 | apache-2.0 | 2024-09-02 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-llama-3_1-8b-instruct-v0.4 | NAPS-ai/naps-llama-3_1-8b-instruct-v0.4 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-12 |  | mradermacher/naps-llama-3_1-8b-instruct-v0.4-i1-GGUF,mradermacher/naps-llama-3_1 |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-llama-3_1-instruct-v0.5.0 | NAPS-ai/naps-llama-3_1-instruct-v0.5.0 | hf_id |  | 8.03 | apache-2.0 | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | kms7530/chemeng_llama-3-8b-Instruct-bnb-4bit_24_1_100_1 | kms7530/chemeng_llama-3-8b-Instruct-bnb-4bit_24_1_100_1 | hf_id |  | 8.0 | apache-2.0 | 2024-10-10 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Lucie-Boosted-7B-Instruct | jpacifico/Lucie-Boosted-7B-Instruct | hf_id | text-generation | 6.707 | apache-2.0 | 2025-01-16 |  | mradermacher/Lucie-Boosted-7B-Instruct-i1-GGUF,mradermacher/Lucie-Boosted-7B-Ins |  |
| open_llm_leaderboard_v2 | jpacifico/Lucie-7B-Instruct-DPO-v1.1 | jpacifico/Lucie-7B-Instruct-DPO-v1.1 | hf_id | text-generation | 6.707 | apache-2.0 | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Distilucie-7B-Math-Instruct-DPO-v0.1 | jpacifico/Distilucie-7B-Math-Instruct-DPO-v0.1 | hf_id | text-generation | 6.707 | apache-2.0 | 2025-03-02 |  | mradermacher/Distilucie-7B-Math-Instruct-DPO-v0.1-i1-GGUF,mradermacher/Distiluci |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-3B-Instruct-DPO-v1.2 | jpacifico/Chocolatine-3B-Instruct-DPO-v1.2 | hf_id | text-generation | 3.821 | mit | 2024-08-22 |  | MaziyarPanahi/Chocolatine-3B-Instruct-DPO-v1.2-GGUF,bartowski/Chocolatine-3B-Ins |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-3B-Instruct-DPO-v1.0 | jpacifico/Chocolatine-3B-Instruct-DPO-v1.0 | hf_id | text-generation | 3.821 | apache-2.0 | 2024-07-11 |  | mradermacher/Chocolatine-3B-Instruct-DPO-v1.0-i1-GGUF,mradermacher/Chocolatine-3 |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-3B-Instruct-DPO-Revised | jpacifico/Chocolatine-3B-Instruct-DPO-Revised | hf_id | text-generation | 3.821 | mit | 2024-07-17 |  | jpacifico/Chocolatine-3B-Instruct-DPO-Revised-Q4_K_M-GGUF,mradermacher/Chocolati |  |
| open_llm_leaderboard_v2 | lesubra/ECE-EIFFEL-3Bv3 | lesubra/ECE-EIFFEL-3Bv3 | hf_id |  | 3.821 | apache-2.0 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-EIFFEL-3Bv2 | lesubra/ECE-EIFFEL-3Bv2 | hf_id |  | 3.821 | apache-2.0 | 2024-10-03 |  |  |  |
| open_llm_leaderboard_v2 | lesubra/ECE-EIFFEL-3B | lesubra/ECE-EIFFEL-3B | hf_id |  | 3.821 | apache-2.0 | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | leafspark/Llama-3.1-8B-MultiReflection-Instruct | leafspark/Llama-3.1-8B-MultiReflection-Instruct | hf_id | text-generation | 8.03 | llama3.1 | 2024-09-15 |  | mradermacher/Llama-3.1-8B-MultiReflection-Instruct-i1-GGUF,mradermacher/Llama-3. |  |
| open_llm_leaderboard_v2 | MoonRide/Llama-3.2-3B-Khelavaster | MoonRide/Llama-3.2-3B-Khelavaster | hf_id | text-generation | 3.607 | llama3.2 | 2025-03-10 |  | MoonRide/Llama-3.2-3B-Khelavaster-GGUF,mradermacher/Llama-3.2-3B-Khelavaster-i1- |  |
| open_llm_leaderboard_v2 | kms7530/chemeng_qwen-math-7b_24_1_100_1_nonmath | kms7530/chemeng_qwen-math-7b_24_1_100_1_nonmath | hf_id | text-generation | 7.616 | apache-2.0 | 2024-11-21 |  |  |  |
| open_llm_leaderboard_v2 | kms7530/chemeng_qwen-math-7b_24_1_100_1 | kms7530/chemeng_qwen-math-7b_24_1_100_1 | hf_id |  | 7.0 | apache-2.0 | 2024-10-10 |  |  |  |
| open_llm_leaderboard_v2 | kms7530/chemeng_phi-3-mini-4k-instruct-bnb-4bit_16_4_100_1_nonmath | kms7530/chemeng_phi-3-mini-4k-instruct-bnb-4bit_16_4_100_1_nonmath | hf_id | text-generation | 3.821 | apache-2.0 | 2024-11-23 |  |  |  |
| ruler | GLM4 (9B) | zai-org/glm-4-9b-chat-1m | hf_id |  | 9.484 | other | 2024-06-04 | ruler_128k=0.831 |  |  |
| ruler | ProLong (8B) | princeton-nlp/Llama-3-8B-ProLong-512k-Instruct | hf_id |  | 8.03 | llama3 | 2024-08-22 | ruler_128k=0.816 |  |  |
| ruler | FILM-7B (7B) | In2Training/FILM-7B | name_exact | text-generation | 7.242 | apache-2.0 | 2024-04-15 | ruler_128k=0.271 | mradermacher/FILM-7B-i1-GGUF,mradermacher/FILM-7B-GGUF |  |
| ruler | InternLM2.5 (7B) | internlm/internlm2_5-7b-chat-1m | hf_id | text-generation | 7.738 | other | 2024-06-28 | ruler_128k=0.689 | legraphista/internlm2_5-7b-chat-1m-IMat-GGUF,second-state/internlm2_5-7b-chat-1m |  |
| ruler | GLM3 (6B) | zai-org/chatglm3-6b-128k | hf_id |  | 6.0 |  | 2024-01-30 | ruler_128k=0.42 |  |  |
| ruler | Together (7B) | togethercomputer/Llama-2-7B-32K-Instruct | hf_id | text-generation | 7.0 | llama2 | 2023-08-08 | ruler_128k=0 | TheBloke/Llama-2-7B-32K-Instruct-GGUF,mradermacher/Llama-2-7B-32K-Instruct-i1-GG |  |
| timm_imagenet | vit_so150m2_patch16_reg1_gap_384.sbb_e200_in12k_ft_in1k | timm/vit_so150m2_patch16_reg1_gap_384.sbb_e200_in12k_ft_in1k | hf_id | image-classification | 0.136 | apache-2.0 | 2025-02-14 | imagenet_top1=0.8793 |  |  |
| timm_imagenet | maxvit_base_tf_384.in21k_ft_in1k | timm/maxvit_base_tf_384.in21k_ft_in1k | hf_id | image-classification | 0.12 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8793 |  |  |
| timm_imagenet | vit_large_patch14_clip_224.laion2b_ft_in12k_in1k | timm/vit_large_patch14_clip_224.laion2b_ft_in12k_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-11-01 | imagenet_top1=0.879 |  |  |
| timm_imagenet | convnext_large_mlp.clip_laion2b_augreg_ft_in1k_384 | timm/convnext_large_mlp.clip_laion2b_augreg_ft_in1k_384 | hf_id | image-classification | 0.2 | apache-2.0 | 2023-02-07 | imagenet_top1=0.8789 |  |  |
| timm_imagenet | vit_large_patch14_clip_336.laion2b_ft_in1k | timm/vit_large_patch14_clip_336.laion2b_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2022-11-07 | imagenet_top1=0.8787 |  |  |
| timm_imagenet | vit_large_patch14_clip_224.openai_ft_in1k | timm/vit_large_patch14_clip_224.openai_ft_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-11-02 | imagenet_top1=0.8786 |  |  |
| timm_imagenet | maxvit_rmlp_base_rw_384.sw_in12k_ft_in1k | timm/maxvit_rmlp_base_rw_384.sw_in12k_ft_in1k | hf_id | image-classification | 0.116 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8781 |  |  |
| timm_imagenet | convnext_xlarge.fb_in22k_ft_in1k_384 | timm/convnext_xlarge.fb_in22k_ft_in1k_384 | hf_id | image-classification | 0.35 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8776 |  |  |
| timm_imagenet | deit3_large_patch16_384.fb_in22k_ft_in1k | timm/deit3_large_patch16_384.fb_in22k_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8774 |  |  |
| timm_imagenet | convnextv2_base.fcmae_ft_in22k_in1k_384 | timm/convnextv2_base.fcmae_ft_in22k_in1k_384 | hf_id | image-classification | 0.089 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8764 |  |  |
| timm_imagenet | beit3_large_patch16_224.in22k_ft_in1k | timm/beit3_large_patch16_224.in22k_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2025-05-30 | imagenet_top1=0.8763 |  |  |
| timm_imagenet | vit_huge_patch14_clip_224.laion2b_ft_in1k | timm/vit_huge_patch14_clip_224.laion2b_ft_in1k | hf_id | image-classification | 0.632 | apache-2.0 | 2022-11-01 | imagenet_top1=0.8761 |  |  |
| timm_imagenet | convformer_b36.sail_in22k_ft_in1k_384 | timm/convformer_b36.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.1 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8761 |  |  |
| timm_imagenet | beit3_large_patch16_224.indomain_in22k_ft_in1k | timm/beit3_large_patch16_224.indomain_in22k_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2025-05-30 | imagenet_top1=0.8753 |  |  |
| timm_imagenet | mambaout_base_plus_rw.sw_e150_r384_in12k_ft_in1k | timm/mambaout_base_plus_rw.sw_e150_r384_in12k_ft_in1k | hf_id | image-classification | 0.102 | apache-2.0 | 2024-10-14 | imagenet_top1=0.8751 |  |  |
| timm_imagenet | convnextv2_large.fcmae_ft_in22k_in1k | timm/convnextv2_large.fcmae_ft_in22k_in1k | hf_id | image-classification | 0.198 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8749 |  |  |
| timm_imagenet | beit_large_patch16_224.in22k_ft_in22k_in1k | timm/beit_large_patch16_224.in22k_ft_in22k_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8749 |  |  |
| timm_imagenet | maxxvitv2_rmlp_base_rw_384.sw_in12k_ft_in1k | timm/maxxvitv2_rmlp_base_rw_384.sw_in12k_ft_in1k | hf_id | image-classification | 0.116 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8748 |  |  |
| timm_imagenet | swinv2_large_window12to24_192to384.ms_in22k_ft_in1k | timm/swinv2_large_window12to24_192to384.ms_in22k_ft_in1k | hf_id | image-classification | 0.203 | mit | 2023-03-18 | imagenet_top1=0.8747 |  |  |
| timm_imagenet | caformer_m36.sail_in22k_ft_in1k_384 | timm/caformer_m36.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8747 |  |  |
| timm_imagenet | convnext_large.fb_in22k_ft_in1k_384 | timm/convnext_large.fb_in22k_ft_in1k_384 | hf_id | image-classification | 0.198 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8746 |  |  |
| timm_imagenet | caformer_b36.sail_in22k_ft_in1k | timm/caformer_b36.sail_in22k_ft_in1k | hf_id | image-classification | 0.099 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8745 |  |  |
| timm_imagenet | beitv2_large_patch16_224.in1k_ft_in1k | timm/beitv2_large_patch16_224.in1k_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2023-05-08 | imagenet_top1=0.8741 |  |  |
| timm_imagenet | coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k | timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k | hf_id | image-classification | 0.074 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8739 |  |  |
| timm_imagenet | convnext_xlarge.fb_in22k_ft_in1k | timm/convnext_xlarge.fb_in22k_ft_in1k | hf_id | image-classification | 0.35 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8738 |  |  |
| timm_imagenet | vit_so150m_patch16_reg4_gap_384.sbb_e250_in12k_ft_in1k | timm/vit_so150m_patch16_reg4_gap_384.sbb_e250_in12k_ft_in1k | hf_id | image-classification | 0.134 | apache-2.0 | 2025-01-17 | imagenet_top1=0.8737 |  |  |
| timm_imagenet | convnext_large_mlp.clip_laion2b_augreg_ft_in1k | timm/convnext_large_mlp.clip_laion2b_augreg_ft_in1k | hf_id | image-classification | 0.2 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8734 |  |  |
| timm_imagenet | vit_so150m2_patch16_reg1_gap_256.sbb_e200_in12k_ft_in1k | timm/vit_so150m2_patch16_reg1_gap_256.sbb_e200_in12k_ft_in1k | hf_id | image-classification | 0.136 | apache-2.0 | 2025-02-14 | imagenet_top1=0.8732 |  |  |
| timm_imagenet | seresnextaa201d_32x8d.sw_in12k_ft_in1k_384 | timm/seresnextaa201d_32x8d.sw_in12k_ft_in1k_384 | hf_id | image-classification | 0.15 | apache-2.0 | 2023-07-26 | imagenet_top1=0.873 |  |  |
| timm_imagenet | vit_large_patch14_clip_224.laion2b_ft_in1k | timm/vit_large_patch14_clip_224.laion2b_ft_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-11-01 | imagenet_top1=0.8729 |  |  |
| timm_imagenet | deit3_huge_patch14_224.fb_in22k_ft_in1k | timm/deit3_huge_patch14_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.632 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8718 |  |  |
| timm_imagenet | swin_large_patch4_window12_384.ms_in22k_ft_in1k | timm/swin_large_patch4_window12_384.ms_in22k_ft_in1k | hf_id | image-classification | 0.2 | mit | 2023-03-18 | imagenet_top1=0.8714 |  |  |
| timm_imagenet | swinv2_base_window12to24_192to384.ms_in22k_ft_in1k | timm/swinv2_base_window12to24_192to384.ms_in22k_ft_in1k | hf_id | image-classification | 0.095 | mit | 2023-03-18 | imagenet_top1=0.8714 |  |  |
| timm_imagenet | vit_large_patch16_384.augreg_in21k_ft_in1k | timm/vit_large_patch16_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2022-12-22 | imagenet_top1=0.871 |  |  |
| timm_imagenet | volo_d5_512.sail_in1k | timm/volo_d5_512.sail_in1k | hf_id | image-classification | 0.296 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8707 |  |  |
| timm_imagenet | vit_base_patch16_clip_384.openai_ft_in12k_in1k | timm/vit_base_patch16_clip_384.openai_ft_in12k_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-30 | imagenet_top1=0.8703 |  |  |
| timm_imagenet | convformer_b36.sail_in22k_ft_in1k | timm/convformer_b36.sail_in22k_ft_in1k | hf_id | image-classification | 0.1 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8699 |  |  |
| timm_imagenet | deit3_large_patch16_224.fb_in22k_ft_in1k | timm/deit3_large_patch16_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8699 |  |  |
| timm_imagenet | volo_d5_448.sail_in1k | timm/volo_d5_448.sail_in1k | hf_id | image-classification | 0.296 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8697 |  |  |
| timm_imagenet | swinv2_large_window12to16_192to256.ms_in22k_ft_in1k | timm/swinv2_large_window12to16_192to256.ms_in22k_ft_in1k | hf_id | image-classification | 0.198 | mit | 2023-03-18 | imagenet_top1=0.8693 |  |  |
| timm_imagenet | mambaout_base_plus_rw.sw_e150_in12k_ft_in1k | timm/mambaout_base_plus_rw.sw_e150_in12k_ft_in1k | hf_id | image-classification | 0.102 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8692 |  |  |
| timm_imagenet | maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k | timm/maxvit_rmlp_base_rw_224.sw_in12k_ft_in1k | hf_id | image-classification | 0.116 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8691 |  |  |
| timm_imagenet | convformer_m36.sail_in22k_ft_in1k_384 | timm/convformer_m36.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.057 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8687 |  |  |
| timm_imagenet | caformer_s36.sail_in22k_ft_in1k_384 | timm/caformer_s36.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.039 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8686 |  |  |
| timm_imagenet | tf_efficientnet_b7.ns_jft_in1k | timm/tf_efficientnet_b7.ns_jft_in1k | hf_id | image-classification | 0.067 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8685 |  |  |
| timm_imagenet | hiera_huge_224.mae_in1k_ft_in1k | timm/hiera_huge_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.673 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8684 |  |  |
| timm_imagenet | regnety_320.swag_ft_in1k | timm/regnety_320.swag_ft_in1k | hf_id | image-classification | 0.145 | cc-by-nc-4.0 | 2023-03-21 | imagenet_top1=0.8683 |  |  |
| timm_imagenet | convnext_base.fb_in22k_ft_in1k_384 | timm/convnext_base.fb_in22k_ft_in1k_384 | hf_id | image-classification | 0.089 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8683 |  |  |
| timm_imagenet | beit_base_patch16_384.in22k_ft_in22k_in1k | timm/beit_base_patch16_384.in22k_ft_in22k_in1k | hf_id | image-classification | 0.091 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8681 |  |  |
| timm_imagenet | tf_efficientnetv2_l.in21k_ft_in1k | timm/tf_efficientnetv2_l.in21k_ft_in1k | hf_id | image-classification | 0.119 | apache-2.0 | 2022-12-13 | imagenet_top1=0.868 |  |  |
| timm_imagenet | volo_d4_448.sail_in1k | timm/volo_d4_448.sail_in1k | hf_id | image-classification | 0.193 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8679 |  |  |
| timm_imagenet | deit3_base_patch16_384.fb_in22k_ft_in1k | timm/deit3_base_patch16_384.fb_in22k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8674 |  |  |
| timm_imagenet | vit_so150m_patch16_reg4_gap_256.sbb_e250_in12k_ft_in1k | timm/vit_so150m_patch16_reg4_gap_256.sbb_e250_in12k_ft_in1k | hf_id | image-classification | 0.134 | apache-2.0 | 2025-01-18 | imagenet_top1=0.8672 |  |  |
| timm_imagenet | maxxvitv2_rmlp_base_rw_224.sw_in12k_ft_in1k | timm/maxxvitv2_rmlp_base_rw_224.sw_in12k_ft_in1k | hf_id | image-classification | 0.116 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8664 |  |  |
| timm_imagenet | vit_base_patch16_clip_384.laion2b_ft_in1k | timm/vit_base_patch16_clip_384.laion2b_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-09 | imagenet_top1=0.8664 |  |  |
| timm_imagenet | vit_betwixt_patch16_reg4_gap_384.sbb2_e200_in12k_ft_in1k | timm/vit_betwixt_patch16_reg4_gap_384.sbb2_e200_in12k_ft_in1k | hf_id | image-classification | 0.061 | apache-2.0 | 2024-08-21 | imagenet_top1=0.8662 |  |  |
| timm_imagenet | convnextv2_huge.fcmae_ft_in1k | timm/convnextv2_huge.fcmae_ft_in1k | hf_id | image-classification | 0.66 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8662 |  |  |
| timm_imagenet | vit_mediumd_patch16_reg4_gap_256.sbb2_e200_in12k_ft_in1k | timm/vit_mediumd_patch16_reg4_gap_256.sbb2_e200_in12k_ft_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2024-08-21 | imagenet_top1=0.8661 |  |  |
| timm_imagenet | caformer_m36.sail_in22k_ft_in1k | timm/caformer_m36.sail_in22k_ft_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8661 |  |  |
| timm_imagenet | maxvit_base_tf_512.in1k | timm/maxvit_base_tf_512.in1k | hf_id | image-classification | 0.12 | apache-2.0 | 2022-12-02 | imagenet_top1=0.866 |  |  |
| timm_imagenet | coatnet_2_rw_224.sw_in12k_ft_in1k | timm/coatnet_2_rw_224.sw_in12k_ft_in1k | hf_id | image-classification | 0.074 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8658 |  |  |
| timm_imagenet | nextvit_large.bd_ssld_6m_in1k_384 | timm/nextvit_large.bd_ssld_6m_in1k_384 | hf_id | image-classification | 0.058 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8654 |  |  |
| timm_imagenet | coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k | timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k | hf_id | image-classification | 0.074 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8654 |  |  |
| timm_imagenet | maxvit_large_tf_512.in1k | timm/maxvit_large_tf_512.in1k | hf_id | image-classification | 0.213 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8653 |  |  |
| timm_imagenet | seresnextaa101d_32x8d.sw_in12k_ft_in1k | timm/seresnextaa101d_32x8d.sw_in12k_ft_in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8652 |  |  |
| timm_imagenet | volo_d3_448.sail_in1k | timm/volo_d3_448.sail_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8651 |  |  |
| timm_imagenet | beitv2_base_patch16_224.in1k_ft_in22k_in1k | timm/beitv2_base_patch16_224.in1k_ft_in22k_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8649 |  |  |
| timm_imagenet | convnext_base.clip_laiona_augreg_ft_in1k_384 | timm/convnext_base.clip_laiona_augreg_ft_in1k_384 | hf_id | image-classification | 0.089 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8649 |  |  |
| timm_imagenet | cait_m48_448.fb_dist_in1k | timm/cait_m48_448.fb_dist_in1k | hf_id | image-classification | 0.356 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8648 |  |  |
| timm_imagenet | tf_efficientnet_b6.ns_jft_in1k | timm/tf_efficientnet_b6.ns_jft_in1k | hf_id | image-classification | 0.043 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8648 |  |  |
| timm_imagenet | swin_base_patch4_window12_384.ms_in22k_ft_in1k | timm/swin_base_patch4_window12_384.ms_in22k_ft_in1k | hf_id | image-classification | 0.091 | mit | 2023-03-18 | imagenet_top1=0.8644 |  |  |
| timm_imagenet | caformer_b36.sail_in1k_384 | timm/caformer_b36.sail_in1k_384 | hf_id | image-classification | 0.099 | apache-2.0 | 2023-05-05 | imagenet_top1=0.864 |  |  |
| timm_imagenet | efficientvit_l3.r384_in1k | timm/efficientvit_l3.r384_in1k | hf_id | image-classification | 0.246 | apache-2.0 | 2023-11-21 | imagenet_top1=0.864 |  |  |
| timm_imagenet | hgnetv2_b6.ssld_stage2_ft_in1k | timm/hgnetv2_b6.ssld_stage2_ft_in1k | hf_id | image-classification | 0.075 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8638 |  |  |
| timm_imagenet | convnext_base.clip_laion2b_augreg_ft_in12k_in1k | timm/convnext_base.clip_laion2b_augreg_ft_in12k_in1k | hf_id | image-classification | 0.089 | apache-2.0 | 2023-03-31 | imagenet_top1=0.8638 |  |  |
| timm_imagenet | convformer_s36.sail_in22k_ft_in1k_384 | timm/convformer_s36.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.04 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8637 |  |  |
| timm_imagenet | nextvit_base.bd_ssld_6m_in1k_384 | timm/nextvit_base.bd_ssld_6m_in1k_384 | hf_id | image-classification | 0.045 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8637 |  |  |
| timm_imagenet | dm_nfnet_f6.dm_in1k | timm/dm_nfnet_f6.dm_in1k | hf_id | image-classification | 0.438 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8636 |  |  |
| timm_imagenet | swin_large_patch4_window7_224.ms_in22k_ft_in1k | timm/swin_large_patch4_window7_224.ms_in22k_ft_in1k | hf_id | image-classification | 0.197 | mit | 2023-03-18 | imagenet_top1=0.8632 |  |  |
| timm_imagenet | hgnetv2_b6.ssld_stage1_in22k_in1k | timm/hgnetv2_b6.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.075 | apache-2.0 | 2024-02-12 | imagenet_top1=0.863 |  |  |
| timm_imagenet | maxvit_base_tf_384.in1k | timm/maxvit_base_tf_384.in1k | hf_id | image-classification | 0.12 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8629 |  |  |
| timm_imagenet | swinv2_base_window12to16_192to256.ms_in22k_ft_in1k | timm/swinv2_base_window12to16_192to256.ms_in22k_ft_in1k | hf_id | image-classification | 0.089 | mit | 2023-03-18 | imagenet_top1=0.8627 |  |  |
| timm_imagenet | maxvit_large_tf_384.in1k | timm/maxvit_large_tf_384.in1k | hf_id | image-classification | 0.212 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8624 |  |  |
| timm_imagenet | efficientvit_l3.r320_in1k | timm/efficientvit_l3.r320_in1k | hf_id | image-classification | 0.246 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8623 |  |  |
| timm_imagenet | vit_base_patch16_clip_384.openai_ft_in1k | timm/vit_base_patch16_clip_384.openai_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-09 | imagenet_top1=0.8621 |  |  |
| timm_imagenet | vit_base_patch16_clip_224.laion2b_ft_in12k_in1k | timm/vit_base_patch16_clip_224.laion2b_ft_in12k_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-27 | imagenet_top1=0.862 |  |  |
| timm_imagenet | vit_mediumd_patch16_reg4_gap_256.sbb_in12k_ft_in1k | timm/vit_mediumd_patch16_reg4_gap_256.sbb_in12k_ft_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2024-05-10 | imagenet_top1=0.862 |  |  |
| timm_imagenet | vit_large_r50_s32_384.augreg_in21k_ft_in1k | timm/vit_large_r50_s32_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.329 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8619 |  |  |
| timm_imagenet | convnext_small.in12k_ft_in1k_384 | timm/convnext_small.in12k_ft_in1k_384 | hf_id | image-classification | 0.05 | apache-2.0 | 2023-01-18 | imagenet_top1=0.8619 |  |  |
| timm_imagenet | convnext_base.clip_laion2b_augreg_ft_in1k | timm/convnext_base.clip_laion2b_augreg_ft_in1k | hf_id | image-classification | 0.089 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8618 |  |  |
| timm_imagenet | caformer_m36.sail_in1k_384 | timm/caformer_m36.sail_in1k_384 | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8616 |  |  |
| timm_imagenet | convformer_m36.sail_in22k_ft_in1k | timm/convformer_m36.sail_in22k_ft_in1k | hf_id | image-classification | 0.057 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8615 |  |  |
| timm_imagenet | convnextv2_large.fcmae_ft_in1k | timm/convnextv2_large.fcmae_ft_in1k | hf_id | image-classification | 0.198 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8613 |  |  |
| timm_imagenet | maxvit_small_tf_512.in1k | timm/maxvit_small_tf_512.in1k | hf_id | image-classification | 0.069 | apache-2.0 | 2022-12-02 | imagenet_top1=0.861 |  |  |
| timm_imagenet | dm_nfnet_f5.dm_in1k | timm/dm_nfnet_f5.dm_in1k | hf_id | image-classification | 0.377 | apache-2.0 | 2023-03-24 | imagenet_top1=0.861 |  |  |
| timm_imagenet | tf_efficientnet_b5.ns_jft_in1k | timm/tf_efficientnet_b5.ns_jft_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-13 | imagenet_top1=0.861 |  |  |
| timm_imagenet | volo_d5_224.sail_in1k | timm/volo_d5_224.sail_in1k | hf_id | image-classification | 0.295 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8608 |  |  |
| timm_imagenet | cait_m36_384.fb_dist_in1k | timm/cait_m36_384.fb_dist_in1k | hf_id | image-classification | 0.271 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8606 |  |  |
| timm_imagenet | volo_d2_384.sail_in1k | timm/volo_d2_384.sail_in1k | hf_id | image-classification | 0.059 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8605 |  |  |
| timm_imagenet | hiera_large_224.mae_in1k_ft_in1k | timm/hiera_large_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.214 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8605 |  |  |
| timm_imagenet | regnety_160.sw_in12k_ft_in1k | timm/regnety_160.sw_in12k_ft_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8603 |  |  |
| timm_imagenet | xcit_large_24_p8_384.fb_dist_in1k | timm/xcit_large_24_p8_384.fb_dist_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8602 |  |  |
| timm_imagenet | regnety_160.swag_ft_in1k | timm/regnety_160.swag_ft_in1k | hf_id | image-classification | 0.084 | cc-by-nc-4.0 | 2023-03-21 | imagenet_top1=0.8602 |  |  |
| timm_imagenet | vit_base_patch16_384.augreg_in21k_ft_in1k | timm/vit_base_patch16_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8601 |  |  |
| timm_imagenet | regnety_160.lion_in12k_ft_in1k | timm/regnety_160.lion_in12k_ft_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-03-21 | imagenet_top1=0.86 |  |  |
| timm_imagenet | efficientvit_l2.r384_in1k | timm/efficientvit_l2.r384_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8598 |  |  |
| timm_imagenet | nextvit_small.bd_ssld_6m_in1k_384 | timm/nextvit_small.bd_ssld_6m_in1k_384 | hf_id | image-classification | 0.032 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8597 |  |  |
| timm_imagenet | regnety_1280.swag_lc_in1k | timm/regnety_1280.swag_lc_in1k | hf_id | image-classification | 0.645 | cc-by-nc-4.0 | 2023-03-21 | imagenet_top1=0.8596 |  |  |
| timm_imagenet | vit_base_patch16_clip_224.openai_ft_in12k_in1k | timm/vit_base_patch16_clip_224.openai_ft_in12k_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-27 | imagenet_top1=0.8595 |  |  |
| timm_imagenet | efficientvit_l3.r256_in1k | timm/efficientvit_l3.r256_in1k | hf_id | image-classification | 0.246 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8595 |  |  |
| timm_imagenet | efficientnet_b5.sw_in12k_ft_in1k | timm/efficientnet_b5.sw_in12k_ft_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8589 |  |  |
| timm_imagenet | volo_d4_224.sail_in1k | timm/volo_d4_224.sail_in1k | hf_id | image-classification | 0.193 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8587 |  |  |
| timm_imagenet | vit_large_patch16_224.augreg_in21k_ft_in1k | timm/vit_large_patch16_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8586 |  |  |
| timm_imagenet | xcit_medium_24_p8_384.fb_dist_in1k | timm/xcit_medium_24_p8_384.fb_dist_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8584 |  |  |
| timm_imagenet | vit_base_patch8_224.augreg_in21k_ft_in1k | timm/vit_base_patch8_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8584 |  |  |
| timm_imagenet | dm_nfnet_f4.dm_in1k | timm/dm_nfnet_f4.dm_in1k | hf_id | image-classification | 0.316 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8584 |  |  |
| timm_imagenet | deit3_large_patch16_384.fb_in1k | timm/deit3_large_patch16_384.fb_in1k | hf_id | image-classification | 0.305 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8582 |  |  |
| timm_imagenet | efficientvit_l3.r224_in1k | timm/efficientvit_l3.r224_in1k | hf_id | image-classification | 0.246 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8581 |  |  |
| timm_imagenet | vit_base_patch32_clip_448.laion2b_ft_in12k_in1k | timm/vit_base_patch32_clip_448.laion2b_ft_in12k_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-11-05 | imagenet_top1=0.8579 |  |  |
| timm_imagenet | caformer_s36.sail_in22k_ft_in1k | timm/caformer_s36.sail_in22k_ft_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8578 |  |  |
| timm_imagenet | xcit_large_24_p16_384.fb_dist_in1k | timm/xcit_large_24_p16_384.fb_dist_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8578 |  |  |
| timm_imagenet | convformer_b36.sail_in1k_384 | timm/convformer_b36.sail_in1k_384 | hf_id | image-classification | 0.1 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8577 |  |  |
| timm_imagenet | caformer_s36.sail_in1k_384 | timm/caformer_s36.sail_in1k_384 | hf_id | image-classification | 0.039 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8576 |  |  |
| timm_imagenet | convnext_small.fb_in22k_ft_in1k_384 | timm/convnext_small.fb_in22k_ft_in1k_384 | hf_id | image-classification | 0.05 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8575 |  |  |
| timm_imagenet | vit_betwixt_patch16_reg4_gap_256.sbb2_e200_in12k_ft_in1k | timm/vit_betwixt_patch16_reg4_gap_256.sbb2_e200_in12k_ft_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2024-08-21 | imagenet_top1=0.8573 |  |  |
| timm_imagenet | deit3_base_patch16_224.fb_in22k_ft_in1k | timm/deit3_base_patch16_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8573 |  |  |
| timm_imagenet | dm_nfnet_f3.dm_in1k | timm/dm_nfnet_f3.dm_in1k | hf_id | image-classification | 0.255 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8568 |  |  |
| timm_imagenet | tf_efficientnetv2_l.in1k | timm/tf_efficientnetv2_l.in1k | hf_id | image-classification | 0.119 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8566 |  |  |
| timm_imagenet | maxvit_tiny_tf_512.in1k | timm/maxvit_tiny_tf_512.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8566 |  |  |
| timm_imagenet | flexivit_large.1200ep_in1k | timm/flexivit_large.1200ep_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8565 |  |  |
| timm_imagenet | efficientvit_l2.r288_in1k | timm/efficientvit_l2.r288_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8561 |  |  |
| timm_imagenet | beitv2_base_patch16_224.in1k_ft_in1k | timm/beitv2_base_patch16_224.in1k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-05-08 | imagenet_top1=0.856 |  |  |
| timm_imagenet | xcit_small_24_p8_384.fb_dist_in1k | timm/xcit_small_24_p8_384.fb_dist_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8558 |  |  |
| timm_imagenet | convformer_m36.sail_in1k_384 | timm/convformer_m36.sail_in1k_384 | hf_id | image-classification | 0.057 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8558 |  |  |
| timm_imagenet | vit_medium_patch16_gap_384.sw_in12k_ft_in1k | timm/vit_medium_patch16_gap_384.sw_in12k_ft_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8556 |  |  |
| timm_imagenet | maxvit_small_tf_384.in1k | timm/maxvit_small_tf_384.in1k | hf_id | image-classification | 0.069 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8553 |  |  |
| timm_imagenet | flexivit_large.600ep_in1k | timm/flexivit_large.600ep_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8553 |  |  |
| timm_imagenet | nextvit_large.bd_ssld_6m_in1k | timm/nextvit_large.bd_ssld_6m_in1k | hf_id | image-classification | 0.058 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8551 |  |  |
| timm_imagenet | caformer_b36.sail_in1k | timm/caformer_b36.sail_in1k | hf_id | image-classification | 0.099 | apache-2.0 | 2023-05-05 | imagenet_top1=0.855 |  |  |
| timm_imagenet | convnextv2_base.fcmae_ft_in1k | timm/convnextv2_base.fcmae_ft_in1k | hf_id | image-classification | 0.089 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8549 |  |  |
| timm_imagenet | hgnet_base.ssld_in1k | timm/hgnet_base.ssld_in1k | hf_id | image-classification | 0.072 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8549 |  |  |
| timm_imagenet | vit_base_patch16_clip_224.laion2b_ft_in1k | timm/vit_base_patch16_clip_224.laion2b_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-08 | imagenet_top1=0.8549 |  |  |
| timm_imagenet | cait_s36_384.fb_dist_in1k | timm/cait_s36_384.fb_dist_in1k | hf_id | image-classification | 0.068 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8546 |  |  |
| timm_imagenet | beit3_base_patch16_224.indomain_in22k_ft_in1k | timm/beit3_base_patch16_224.indomain_in22k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2025-05-30 | imagenet_top1=0.8545 |  |  |
| timm_imagenet | caformer_s18.sail_in22k_ft_in1k_384 | timm/caformer_s18.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.026 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8544 |  |  |
| timm_imagenet | volo_d3_224.sail_in1k | timm/volo_d3_224.sail_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8544 |  |  |
| timm_imagenet | deit_base_distilled_patch16_384.fb_in1k | timm/deit_base_distilled_patch16_384.fb_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8544 |  |  |
| timm_imagenet | xcit_medium_24_p16_384.fb_dist_in1k | timm/xcit_medium_24_p16_384.fb_dist_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8543 |  |  |
| timm_imagenet | regnety_120.sw_in12k_ft_in1k | timm/regnety_120.sw_in12k_ft_in1k | hf_id | image-classification | 0.052 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8543 |  |  |
| timm_imagenet | vit_betwixt_patch16_reg4_gap_256.sbb_in12k_ft_in1k | timm/vit_betwixt_patch16_reg4_gap_256.sbb_in12k_ft_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8543 |  |  |
| timm_imagenet | convformer_s36.sail_in22k_ft_in1k | timm/convformer_s36.sail_in22k_ft_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8542 |  |  |
| timm_imagenet | vit_base_patch32_clip_384.laion2b_ft_in12k_in1k | timm/vit_base_patch32_clip_384.laion2b_ft_in12k_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-11-05 | imagenet_top1=0.854 |  |  |
| timm_imagenet | xcit_large_24_p8_224.fb_dist_in1k | timm/xcit_large_24_p8_224.fb_dist_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.854 |  |  |
| timm_imagenet | beit3_base_patch16_224.in22k_ft_in1k | timm/beit3_base_patch16_224.in22k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2025-05-30 | imagenet_top1=0.8539 |  |  |
| timm_imagenet | convformer_s36.sail_in1k_384 | timm/convformer_s36.sail_in1k_384 | hf_id | image-classification | 0.04 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8538 |  |  |
| timm_imagenet | efficientvit_l2.r256_in1k | timm/efficientvit_l2.r256_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8538 |  |  |
| timm_imagenet | tf_efficientnet_b8.ap_in1k | timm/tf_efficientnet_b8.ap_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8536 |  |  |
| timm_imagenet | tf_efficientnet_b8.ra_in1k | timm/tf_efficientnet_b8.ra_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8534 |  |  |
| timm_imagenet | convnext_small.in12k_ft_in1k | timm/convnext_small.in12k_ft_in1k | hf_id | image-classification | 0.05 | apache-2.0 | 2023-01-11 | imagenet_top1=0.8532 |  |  |
| timm_imagenet | flexivit_large.300ep_in1k | timm/flexivit_large.300ep_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8528 |  |  |
| timm_imagenet | vit_base_patch16_clip_224.openai_ft_in1k | timm/vit_base_patch16_clip_224.openai_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-11-08 | imagenet_top1=0.8528 |  |  |
| timm_imagenet | mvitv2_large.fb_in1k | timm/mvitv2_large.fb_in1k | hf_id | image-classification | 0.218 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8526 |  |  |
| timm_imagenet | volo_d1_384.sail_in1k | timm/volo_d1_384.sail_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8526 |  |  |
| timm_imagenet | caformer_m36.sail_in1k | timm/caformer_m36.sail_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8524 |  |  |
| timm_imagenet | beit_base_patch16_224.in22k_ft_in22k_in1k | timm/beit_base_patch16_224.in22k_ft_in22k_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8524 |  |  |
| timm_imagenet | vit_base_patch32_clip_384.openai_ft_in12k_in1k | timm/vit_base_patch32_clip_384.openai_ft_in12k_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-11-11 | imagenet_top1=0.8522 |  |  |
| timm_imagenet | tf_efficientnetv2_m.in1k | timm/tf_efficientnetv2_m.in1k | hf_id | image-classification | 0.054 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8521 |  |  |
| timm_imagenet | deit3_huge_patch14_224.fb_in1k | timm/deit3_huge_patch14_224.fb_in1k | hf_id | image-classification | 0.632 | apache-2.0 | 2023-03-28 | imagenet_top1=0.852 |  |  |
| timm_imagenet | volo_d2_224.sail_in1k | timm/volo_d2_224.sail_in1k | hf_id | image-classification | 0.059 | apache-2.0 | 2023-04-13 | imagenet_top1=0.852 |  |  |
| timm_imagenet | inception_next_base.sail_in1k_384 | timm/inception_next_base.sail_in1k_384 | hf_id | image-classification | 0.087 | apache-2.0 | 2023-08-24 | imagenet_top1=0.852 |  |  |
| timm_imagenet | nextvit_base.bd_ssld_6m_in1k | timm/nextvit_base.bd_ssld_6m_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8519 |  |  |
| timm_imagenet | dm_nfnet_f2.dm_in1k | timm/dm_nfnet_f2.dm_in1k | hf_id | image-classification | 0.194 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8518 |  |  |
| timm_imagenet | hgnetv2_b5.ssld_stage2_ft_in1k | timm/hgnetv2_b5.ssld_stage2_ft_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8516 |  |  |
| timm_imagenet | tf_efficientnet_b4.ns_jft_in1k | timm/tf_efficientnet_b4.ns_jft_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8516 |  |  |
| timm_imagenet | convnext_tiny.in12k_ft_in1k_384 | timm/convnext_tiny.in12k_ft_in1k_384 | hf_id | image-classification | 0.029 | apache-2.0 | 2023-01-18 | imagenet_top1=0.8515 |  |  |
| timm_imagenet | regnety_2560.seer_ft_in1k | timm/regnety_2560.seer_ft_in1k | hf_id | image-classification | 1.283 | other | 2023-03-21 | imagenet_top1=0.8514 |  |  |
| timm_imagenet | hiera_base_plus_224.mae_in1k_ft_in1k | timm/hiera_base_plus_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.07 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8514 |  |  |
| timm_imagenet | tf_efficientnet_b7.ap_in1k | timm/tf_efficientnet_b7.ap_in1k | hf_id | image-classification | 0.067 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8513 |  |  |
| timm_imagenet | maxvit_tiny_tf_384.in1k | timm/maxvit_tiny_tf_384.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8511 |  |  |
| timm_imagenet | xcit_small_24_p16_384.fb_dist_in1k | timm/xcit_small_24_p16_384.fb_dist_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.851 |  |  |
| timm_imagenet | resnext101_32x32d.fb_wsl_ig1b_ft_in1k | timm/resnext101_32x32d.fb_wsl_ig1b_ft_in1k | hf_id | image-classification | 0.469 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8509 |  |  |
| timm_imagenet | tiny_vit_21m_224.dist_in22k_ft_in1k | timm/tiny_vit_21m_224.dist_in22k_ft_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-09-01 | imagenet_top1=0.8509 |  |  |
| timm_imagenet | deit3_base_patch16_384.fb_in1k | timm/deit3_base_patch16_384.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8509 |  |  |
| timm_imagenet | xcit_medium_24_p8_224.fb_dist_in1k | timm/xcit_medium_24_p8_224.fb_dist_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8508 |  |  |
| timm_imagenet | xcit_small_12_p8_384.fb_dist_in1k | timm/xcit_small_12_p8_384.fb_dist_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8507 |  |  |
| timm_imagenet | cait_s24_384.fb_dist_in1k | timm/cait_s24_384.fb_dist_in1k | hf_id | image-classification | 0.047 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8505 |  |  |
| timm_imagenet | efficientvit_l2.r224_in1k | timm/efficientvit_l2.r224_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8505 |  |  |
| timm_imagenet | caformer_s18.sail_in1k_384 | timm/caformer_s18.sail_in1k_384 | hf_id | image-classification | 0.026 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8504 |  |  |
| timm_imagenet | regnetz_e8.ra3_in1k | timm/regnetz_e8.ra3_in1k | hf_id | image-classification | 0.058 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8502 |  |  |
| timm_imagenet | resnetrs420.tf_in1k | timm/resnetrs420.tf_in1k | hf_id | image-classification | 0.192 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8501 |  |  |
| timm_imagenet | convformer_s18.sail_in22k_ft_in1k_384 | timm/convformer_s18.sail_in22k_ft_in1k_384 | hf_id | image-classification | 0.027 | apache-2.0 | 2023-05-05 | imagenet_top1=0.85 |  |  |
| timm_imagenet | mambaout_base_tall_rw.sw_e500_in1k | timm/mambaout_base_tall_rw.sw_e500_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8499 |  |  |
| timm_imagenet | ecaresnet269d.ra2_in1k | timm/ecaresnet269d.ra2_in1k | hf_id | image-classification | 0.102 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8497 |  |  |
| timm_imagenet | mambaout_base_wide_rw.sw_e500_in1k | timm/mambaout_base_wide_rw.sw_e500_in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8497 |  |  |
| timm_imagenet | vit_medium_patch16_reg4_gap_256.sbb_in12k_ft_in1k | timm/vit_medium_patch16_reg4_gap_256.sbb_in12k_ft_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2024-05-20 | imagenet_top1=0.8496 |  |  |
| timm_imagenet | efficientnet_h_b5.sw_r448_e450_in1k | timm/efficientnet_h_b5.sw_r448_e450_in1k | hf_id | image-classification | 0.046 | apache-2.0 | 2025-10-29 | imagenet_top1=0.8494 |  |  |
| timm_imagenet | coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k | timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k | hf_id | image-classification | 0.042 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8494 |  |  |
| timm_imagenet | maxvit_large_tf_224.in1k | timm/maxvit_large_tf_224.in1k | hf_id | image-classification | 0.212 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8494 |  |  |
| timm_imagenet | resnetv2_152x4_bit.goog_in21k_ft_in1k | timm/resnetv2_152x4_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.937 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8494 |  |  |
| timm_imagenet | xcit_large_24_p16_224.fb_dist_in1k | timm/xcit_large_24_p16_224.fb_dist_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8494 |  |  |
| timm_imagenet | hgnetv2_b5.ssld_stage1_in22k_in1k | timm/hgnetv2_b5.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8493 |  |  |
| timm_imagenet | nextvit_large.bd_in1k_384 | timm/nextvit_large.bd_in1k_384 | hf_id | image-classification | 0.058 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8493 |  |  |
| timm_imagenet | efficientnet_x_b5.sw_r448_e450_in1k | timm/efficientnet_x_b5.sw_r448_e450_in1k | hf_id | image-classification | 0.034 | apache-2.0 | 2025-10-29 | imagenet_top1=0.8493 |  |  |
| timm_imagenet | tf_efficientnet_b7.ra_in1k | timm/tf_efficientnet_b7.ra_in1k | hf_id | image-classification | 0.067 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8493 |  |  |
| timm_imagenet | hiera_small_abswin_256.sbb2_e200_in12k_ft_in1k | timm/hiera_small_abswin_256.sbb2_e200_in12k_ft_in1k | hf_id | image-classification | 0.034 | apache-2.0 | 2024-08-21 | imagenet_top1=0.8491 |  |  |
| timm_imagenet | maxvit_base_tf_224.in1k | timm/maxvit_base_tf_224.in1k | hf_id | image-classification | 0.12 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8488 |  |  |
| timm_imagenet | xcit_small_24_p8_224.fb_dist_in1k | timm/xcit_small_24_p8_224.fb_dist_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8488 |  |  |
| timm_imagenet | nextvit_small.bd_ssld_6m_in1k | timm/nextvit_small.bd_ssld_6m_in1k | hf_id | image-classification | 0.032 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8487 |  |  |
| timm_imagenet | convnext_large.fb_in1k | timm/convnext_large.fb_in1k | hf_id | image-classification | 0.198 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8486 |  |  |
| timm_imagenet | deit3_small_patch16_384.fb_in22k_ft_in1k | timm/deit3_small_patch16_384.fb_in22k_ft_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8485 |  |  |
| timm_imagenet | vit_large_patch16_rope_mixed_ape_224.naver_in1k | timm/vit_large_patch16_rope_mixed_ape_224.naver_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8485 |  |  |
| timm_imagenet | mambaout_base_short_rw.sw_e500_in1k | timm/mambaout_base_short_rw.sw_e500_in1k | hf_id | image-classification | 0.089 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8484 |  |  |
| timm_imagenet | vit_large_patch16_rope_mixed_224.naver_in1k | timm/vit_large_patch16_rope_mixed_224.naver_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8484 |  |  |
| timm_imagenet | efficientnetv2_rw_m.agc_in1k | timm/efficientnetv2_rw_m.agc_in1k | hf_id | image-classification | 0.054 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8483 |  |  |
| timm_imagenet | convformer_b36.sail_in1k | timm/convformer_b36.sail_in1k | hf_id | image-classification | 0.1 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8483 |  |  |
| timm_imagenet | tf_efficientnet_b6.ap_in1k | timm/tf_efficientnet_b6.ap_in1k | hf_id | image-classification | 0.043 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8479 |  |  |
| timm_imagenet | mobilenetv4_conv_aa_large.e230_r384_in12k_ft_in1k | timm/mobilenetv4_conv_aa_large.e230_r384_in12k_ft_in1k | hf_id | image-classification | 0.033 | apache-2.0 | 2024-07-25 | imagenet_top1=0.8477 |  |  |
| timm_imagenet | deit3_large_patch16_224.fb_in1k | timm/deit3_large_patch16_224.fb_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8477 |  |  |
| timm_imagenet | xcit_small_12_p16_384.fb_dist_in1k | timm/xcit_small_12_p16_384.fb_dist_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8473 |  |  |
| timm_imagenet | mambaout_base.in1k | timm/mambaout_base.in1k | hf_id | image-classification | 0.085 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8473 |  |  |
| timm_imagenet | eca_nfnet_l2.ra3_in1k | timm/eca_nfnet_l2.ra3_in1k | hf_id | image-classification | 0.057 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8471 |  |  |
| timm_imagenet | resnetrs350.tf_in1k | timm/resnetrs350.tf_in1k | hf_id | image-classification | 0.164 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8471 |  |  |
| timm_imagenet | nextvit_base.bd_in1k_384 | timm/nextvit_base.bd_in1k_384 | hf_id | image-classification | 0.045 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8471 |  |  |
| timm_imagenet | dm_nfnet_f1.dm_in1k | timm/dm_nfnet_f1.dm_in1k | hf_id | image-classification | 0.133 | apache-2.0 | 2023-03-24 | imagenet_top1=0.847 |  |  |
| timm_imagenet | flexivit_base.1200ep_in1k | timm/flexivit_base.1200ep_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8468 |  |  |
| timm_imagenet | vit_large_patch16_rope_ape_224.naver_in1k | timm/vit_large_patch16_rope_ape_224.naver_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8466 |  |  |
| timm_imagenet | regnety_320.swag_lc_in1k | timm/regnety_320.swag_lc_in1k | hf_id | image-classification | 0.145 | cc-by-nc-4.0 | 2023-03-21 | imagenet_top1=0.8465 |  |  |
| timm_imagenet | vit_large_patch16_rope_224.naver_in1k | timm/vit_large_patch16_rope_224.naver_in1k | hf_id | image-classification | 0.304 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8465 |  |  |
| timm_imagenet | maxxvit_rmlp_small_rw_256.sw_in1k | timm/maxxvit_rmlp_small_rw_256.sw_in1k | hf_id | image-classification | 0.066 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8463 |  |  |
| timm_imagenet | swinv2_base_window16_256.ms_in1k | timm/swinv2_base_window16_256.ms_in1k | hf_id | image-classification | 0.089 | mit | 2023-03-18 | imagenet_top1=0.8461 |  |  |
| timm_imagenet | fastvit_ma36.apple_dist_in1k | timm/fastvit_ma36.apple_dist_in1k | hf_id | image-classification | 0.044 | other | 2023-08-23 | imagenet_top1=0.8461 |  |  |
| timm_imagenet | coatnet_rmlp_2_rw_224.sw_in1k | timm/coatnet_rmlp_2_rw_224.sw_in1k | hf_id | image-classification | 0.074 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8461 |  |  |
| timm_imagenet | mambaout_small_rw.sw_e450_in1k | timm/mambaout_small_rw.sw_e450_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2024-10-11 | imagenet_top1=0.846 |  |  |
| timm_imagenet | rexnetr_300.sw_in12k_ft_in1k | timm/rexnetr_300.sw_in12k_ft_in1k | hf_id | image-classification | 0.035 | apache-2.0 | 2023-03-20 | imagenet_top1=0.8458 |  |  |
| timm_imagenet | seresnextaa101d_32x8d.ah_in1k | timm/seresnextaa101d_32x8d.ah_in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8458 |  |  |
| timm_imagenet | hiera_small_abswin_256.sbb2_pd_e200_in12k_ft_in1k | timm/hiera_small_abswin_256.sbb2_pd_e200_in12k_ft_in1k | hf_id | image-classification | 0.034 | apache-2.0 | 2024-08-21 | imagenet_top1=0.8456 |  |  |
| timm_imagenet | flexivit_base.600ep_in1k | timm/flexivit_base.600ep_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8456 |  |  |
| timm_imagenet | deit3_medium_patch16_224.fb_in22k_ft_in1k | timm/deit3_medium_patch16_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8455 |  |  |
| timm_imagenet | resnest269e.in1k | timm/resnest269e.in1k | hf_id | image-classification | 0.111 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8454 |  |  |
| timm_imagenet | vit_base_patch16_224.augreg_in21k_ft_in1k | timm/vit_base_patch16_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8453 |  |  |
| timm_imagenet | hiera_base_224.mae_in1k_ft_in1k | timm/hiera_base_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.052 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8453 |  |  |
| timm_imagenet | caformer_s36.sail_in1k | timm/caformer_s36.sail_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8453 |  |  |
| timm_imagenet | mambaout_small.in1k | timm/mambaout_small.in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8451 |  |  |
| timm_imagenet | regnetz_040_h.ra3_in1k | timm/regnetz_040_h.ra3_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2023-03-21 | imagenet_top1=0.845 |  |  |
| timm_imagenet | maxvit_rmlp_small_rw_224.sw_in1k | timm/maxvit_rmlp_small_rw_224.sw_in1k | hf_id | image-classification | 0.065 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8449 |  |  |
| timm_imagenet | convformer_m36.sail_in1k | timm/convformer_m36.sail_in1k | hf_id | image-classification | 0.057 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8449 |  |  |
| timm_imagenet | hrnet_w48_ssld.paddle_in1k | timm/hrnet_w48_ssld.paddle_in1k | hf_id | image-classification | 0.078 | mit | 2023-04-24 | imagenet_top1=0.8448 |  |  |
| timm_imagenet | swin_base_patch4_window12_384.ms_in1k | timm/swin_base_patch4_window12_384.ms_in1k | hf_id | image-classification | 0.091 | mit | 2023-03-18 | imagenet_top1=0.8448 |  |  |
| timm_imagenet | resnetv2_152x2_bit.goog_in21k_ft_in1k | timm/resnetv2_152x2_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.236 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8447 |  |  |
| timm_imagenet | convnext_base.fb_in1k | timm/convnext_base.fb_in1k | hf_id | image-classification | 0.089 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8447 |  |  |
| timm_imagenet | efficientvit_l1.r224_in1k | timm/efficientvit_l1.r224_in1k | hf_id | image-classification | 0.053 | apache-2.0 | 2023-11-21 | imagenet_top1=0.8446 |  |  |
| timm_imagenet | maxvit_small_tf_224.in1k | timm/maxvit_small_tf_224.in1k | hf_id | image-classification | 0.069 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8445 |  |  |
| timm_imagenet | resnetrs200.tf_in1k | timm/resnetrs200.tf_in1k | hf_id | image-classification | 0.093 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8445 |  |  |
| timm_imagenet | vit_medium_patch16_gap_256.sw_in12k_ft_in1k | timm/vit_medium_patch16_gap_256.sw_in12k_ft_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8444 |  |  |
| timm_imagenet | resnetrs270.tf_in1k | timm/resnetrs270.tf_in1k | hf_id | image-classification | 0.13 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8444 |  |  |
| timm_imagenet | vit_large_r50_s32_224.augreg_in21k_ft_in1k | timm/vit_large_r50_s32_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.329 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8443 |  |  |
| timm_imagenet | resnetv2_101x3_bit.goog_in21k_ft_in1k | timm/resnetv2_101x3_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.388 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8443 |  |  |
| timm_imagenet | regnety_1280.seer_ft_in1k | timm/regnety_1280.seer_ft_in1k | hf_id | image-classification | 0.645 | other | 2023-03-21 | imagenet_top1=0.8443 |  |  |
| timm_imagenet | tf_efficientnet_b7.aa_in1k | timm/tf_efficientnet_b7.aa_in1k | hf_id | image-classification | 0.067 | apache-2.0 | 2023-04-27 | imagenet_top1=0.8442 |  |  |
| timm_imagenet | mvitv2_base.fb_in1k | timm/mvitv2_base.fb_in1k | hf_id | image-classification | 0.051 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8442 |  |  |
| timm_imagenet | resmlp_big_24_224.fb_in22k_ft_in1k | timm/resmlp_big_24_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.129 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8441 |  |  |
| timm_imagenet | flexivit_base.300ep_in1k | timm/flexivit_base.300ep_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.844 |  |  |
| timm_imagenet | convformer_s18.sail_in1k_384 | timm/convformer_s18.sail_in1k_384 | hf_id | image-classification | 0.027 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8439 |  |  |
| timm_imagenet | seresnext101d_32x8d.ah_in1k | timm/seresnext101d_32x8d.ah_in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8438 |  |  |
| timm_imagenet | xcit_large_24_p8_224.fb_in1k | timm/xcit_large_24_p8_224.fb_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8438 |  |  |
| timm_imagenet | hgnet_small.ssld_in1k | timm/hgnet_small.ssld_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8437 |  |  |
| timm_imagenet | mobilenetv4_hybrid_large.ix_e600_r384_in1k | timm/mobilenetv4_hybrid_large.ix_e600_r384_in1k | hf_id | image-classification | 0.038 | apache-2.0 | 2024-06-24 | imagenet_top1=0.8435 |  |  |
| timm_imagenet | seresnet152d.ra2_in1k | timm/seresnet152d.ra2_in1k | hf_id | image-classification | 0.067 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8434 |  |  |
| timm_imagenet | vit_mediumd_patch16_rope_reg1_gap_256.sbb_in1k | timm/vit_mediumd_patch16_rope_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.064 | mit | 2024-05-10 | imagenet_top1=0.8432 |  |  |
| timm_imagenet | xcit_medium_24_p16_224.fb_dist_in1k | timm/xcit_medium_24_p16_224.fb_dist_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8429 |  |  |
| timm_imagenet | vit_base_patch16_224_miil.in21k_ft_in1k | timm/vit_base_patch16_224_miil.in21k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8428 |  |  |
| timm_imagenet | resnext101_32x8d.fb_swsl_ig1b_ft_in1k | timm/resnext101_32x8d.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.089 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8428 |  |  |
| timm_imagenet | mobilenetv4_hybrid_large.e600_r384_in1k | timm/mobilenetv4_hybrid_large.e600_r384_in1k | hf_id | image-classification | 0.038 | apache-2.0 | 2024-06-17 | imagenet_top1=0.8426 |  |  |
| timm_imagenet | tf_efficientnet_b5.ap_in1k | timm/tf_efficientnet_b5.ap_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8426 |  |  |
| timm_imagenet | davit_small.msft_in1k | timm/davit_small.msft_in1k | hf_id | image-classification | 0.05 | apache-2.0 | 2023-01-27 | imagenet_top1=0.8425 |  |  |
| timm_imagenet | xcit_small_12_p8_224.fb_dist_in1k | timm/xcit_small_12_p8_224.fb_dist_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8425 |  |  |
| timm_imagenet | swinv2_base_window8_256.ms_in1k | timm/swinv2_base_window8_256.ms_in1k | hf_id | image-classification | 0.088 | mit | 2023-03-18 | imagenet_top1=0.8425 |  |  |
| timm_imagenet | regnetz_040.ra3_in1k | timm/regnetz_040.ra3_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8424 |  |  |
| timm_imagenet | maxvit_rmlp_tiny_rw_256.sw_in1k | timm/maxvit_rmlp_tiny_rw_256.sw_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8423 |  |  |
| timm_imagenet | swinv2_small_window16_256.ms_in1k | timm/swinv2_small_window16_256.ms_in1k | hf_id | image-classification | 0.051 | mit | 2023-03-18 | imagenet_top1=0.8422 |  |  |
| timm_imagenet | vit_base_patch16_384.orig_in21k_ft_in1k | timm/vit_base_patch16_384.orig_in21k_ft_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8421 |  |  |
| timm_imagenet | crossvit_18_dagger_408.in1k | timm/crossvit_18_dagger_408.in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-24 | imagenet_top1=0.842 |  |  |
| timm_imagenet | seresnext101_32x8d.ah_in1k | timm/seresnext101_32x8d.ah_in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8419 |  |  |
| timm_imagenet | resnext101_32x16d.fb_wsl_ig1b_ft_in1k | timm/resnext101_32x16d.fb_wsl_ig1b_ft_in1k | hf_id | image-classification | 0.194 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8417 |  |  |
| timm_imagenet | efficientvit_b3.r288_in1k | timm/efficientvit_b3.r288_in1k | hf_id | image-classification | 0.049 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8416 |  |  |
| timm_imagenet | regnetz_d8_evos.ch_in1k | timm/regnetz_d8_evos.ch_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8414 |  |  |
| timm_imagenet | tf_efficientnet_b6.aa_in1k | timm/tf_efficientnet_b6.aa_in1k | hf_id | image-classification | 0.043 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8412 |  |  |
| timm_imagenet | resnetaa101d.sw_in12k_ft_in1k | timm/resnetaa101d.sw_in12k_ft_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8411 |  |  |
| timm_imagenet | convnext_tiny.fb_in22k_ft_in1k_384 | timm/convnext_tiny.fb_in22k_ft_in1k_384 | hf_id | image-classification | 0.029 | apache-2.0 | 2022-12-13 | imagenet_top1=0.841 |  |  |
| timm_imagenet | inception_next_base.sail_in1k | timm/inception_next_base.sail_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-08-24 | imagenet_top1=0.841 |  |  |
| timm_imagenet | caformer_s18.sail_in22k_ft_in1k | timm/caformer_s18.sail_in22k_ft_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8409 |  |  |
| timm_imagenet | edgenext_base.in21k_ft_in1k | timm/edgenext_base.in21k_ft_in1k | hf_id | image-classification | 0.019 | mit | 2023-04-23 | imagenet_top1=0.8408 |  |  |
| timm_imagenet | convformer_s36.sail_in1k | timm/convformer_s36.sail_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8407 |  |  |
| timm_imagenet | vit_small_r26_s32_384.augreg_in21k_ft_in1k | timm/vit_small_r26_s32_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.036 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8407 |  |  |
| timm_imagenet | cait_xs24_384.fb_dist_in1k | timm/cait_xs24_384.fb_dist_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8406 |  |  |
| timm_imagenet | eca_nfnet_l1.ra2_in1k | timm/eca_nfnet_l1.ra2_in1k | hf_id | image-classification | 0.041 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8406 |  |  |
| timm_imagenet | tf_efficientnet_b3.ns_jft_in1k | timm/tf_efficientnet_b3.ns_jft_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8405 |  |  |
| timm_imagenet | regnetz_d8.ra3_in1k | timm/regnetz_d8.ra3_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8404 |  |  |
| timm_imagenet | nextvit_small.bd_in1k_384 | timm/nextvit_small.bd_in1k_384 | hf_id | image-classification | 0.032 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8404 |  |  |
| timm_imagenet | regnetz_d32.ra3_in1k | timm/regnetz_d32.ra3_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8403 |  |  |
| timm_imagenet | fastvit_sa36.apple_dist_in1k | timm/fastvit_sa36.apple_dist_in1k | hf_id | image-classification | 0.032 | other | 2023-08-23 | imagenet_top1=0.8403 |  |  |
| timm_imagenet | resnetv2_50x3_bit.goog_in21k_ft_in1k | timm/resnetv2_50x3_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.217 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8398 |  |  |
| timm_imagenet | resnet200d.ra2_in1k | timm/resnet200d.ra2_in1k | hf_id | image-classification | 0.065 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8398 |  |  |
| timm_imagenet | edgenext_base.usi_in1k | timm/edgenext_base.usi_in1k | hf_id | image-classification | 0.019 | mit | 2023-04-23 | imagenet_top1=0.8397 |  |  |
| timm_imagenet | hgnetv2_b4.ssld_stage2_ft_in1k | timm/hgnetv2_b4.ssld_stage2_ft_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8395 |  |  |
| timm_imagenet | regnety_080.ra3_in1k | timm/regnety_080.ra3_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8394 |  |  |
| timm_imagenet | regnety_640.seer_ft_in1k | timm/regnety_640.seer_ft_in1k | hf_id | image-classification | 0.282 | other | 2023-03-21 | imagenet_top1=0.8392 |  |  |
| timm_imagenet | swin_s3_base_224.ms_in1k | timm/swin_s3_base_224.ms_in1k | hf_id | image-classification | 0.072 | mit | 2023-03-18 | imagenet_top1=0.8392 |  |  |
| timm_imagenet | tresnet_v2_l.miil_in21k_ft_in1k | timm/tresnet_v2_l.miil_in21k_ft_in1k | hf_id | image-classification | 0.046 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8391 |  |  |
| timm_imagenet | vit_betwixt_patch16_rope_reg4_gap_256.sbb_in1k | timm/vit_betwixt_patch16_rope_reg4_gap_256.sbb_in1k | hf_id | image-classification | 0.06 | mit | 2024-05-10 | imagenet_top1=0.8391 |  |  |
| timm_imagenet | tf_efficientnetv2_s.in1k | timm/tf_efficientnetv2_s.in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-13 | imagenet_top1=0.839 |  |  |
| timm_imagenet | vit_base_patch16_rope_mixed_ape_224.naver_in1k | timm/vit_base_patch16_rope_mixed_ape_224.naver_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2025-07-02 | imagenet_top1=0.839 |  |  |
| timm_imagenet | hiera_small_224.mae_in1k_ft_in1k | timm/hiera_small_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.035 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8389 |  |  |
| timm_imagenet | fastvit_ma36.apple_in1k | timm/fastvit_ma36.apple_in1k | hf_id | image-classification | 0.044 | other | 2023-08-23 | imagenet_top1=0.8388 |  |  |
| timm_imagenet | resnest200e.in1k | timm/resnest200e.in1k | hf_id | image-classification | 0.07 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8388 |  |  |
| timm_imagenet | xcit_small_24_p16_224.fb_dist_in1k | timm/xcit_small_24_p16_224.fb_dist_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8388 |  |  |
| timm_imagenet | resnetv2_152x2_bit.goog_teacher_in21k_ft_in1k_384 | timm/resnetv2_152x2_bit.goog_teacher_in21k_ft_in1k_384 | hf_id | image-classification | 0.236 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8386 |  |  |
| timm_imagenet | xcit_small_24_p8_224.fb_in1k | timm/xcit_small_24_p8_224.fb_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8385 |  |  |
| timm_imagenet | swinv2_small_window8_256.ms_in1k | timm/swinv2_small_window8_256.ms_in1k | hf_id | image-classification | 0.05 | mit | 2023-03-18 | imagenet_top1=0.8384 |  |  |
| timm_imagenet | crossvit_15_dagger_408.in1k | timm/crossvit_15_dagger_408.in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8384 |  |  |
| timm_imagenet | tf_efficientnet_b5.ra_in1k | timm/tf_efficientnet_b5.ra_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8383 |  |  |
| timm_imagenet | focalnet_base_lrf.ms_in1k | timm/focalnet_base_lrf.ms_in1k | hf_id | image-classification | 0.089 | mit | 2023-03-18 | imagenet_top1=0.8383 |  |  |
| timm_imagenet | mobilenetv4_conv_aa_large.e600_r384_in1k | timm/mobilenetv4_conv_aa_large.e600_r384_in1k | hf_id | image-classification | 0.033 | apache-2.0 | 2024-07-25 | imagenet_top1=0.8383 |  |  |
| timm_imagenet | vit_small_patch16_384.augreg_in21k_ft_in1k | timm/vit_small_patch16_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8381 |  |  |
| timm_imagenet | vit_medium_patch16_rope_reg1_gap_256.sbb_in1k | timm/vit_medium_patch16_rope_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.039 | mit | 2024-05-10 | imagenet_top1=0.8381 |  |  |
| timm_imagenet | focalnet_base_srf.ms_in1k | timm/focalnet_base_srf.ms_in1k | hf_id | image-classification | 0.088 | mit | 2023-03-18 | imagenet_top1=0.8381 |  |  |
| timm_imagenet | regnety_160.swag_lc_in1k | timm/regnety_160.swag_lc_in1k | hf_id | image-classification | 0.084 | cc-by-nc-4.0 | 2023-03-21 | imagenet_top1=0.8381 |  |  |
| timm_imagenet | vit_base_patch16_rope_mixed_224.naver_in1k | timm/vit_base_patch16_rope_mixed_224.naver_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8381 |  |  |
| timm_imagenet | vit_little_patch16_reg1_gap_256.sbb_in12k_ft_in1k | timm/vit_little_patch16_reg1_gap_256.sbb_in12k_ft_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2024-05-27 | imagenet_top1=0.838 |  |  |
| timm_imagenet | deit3_base_patch16_224.fb_in1k | timm/deit3_base_patch16_224.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.838 |  |  |
| timm_imagenet | xcit_tiny_24_p8_384.fb_dist_in1k | timm/xcit_tiny_24_p8_384.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8378 |  |  |
| timm_imagenet | efficientvit_b3.r256_in1k | timm/efficientvit_b3.r256_in1k | hf_id | image-classification | 0.049 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8378 |  |  |
| timm_imagenet | vit_base_patch16_rope_ape_224.naver_in1k | timm/vit_base_patch16_rope_ape_224.naver_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8378 |  |  |
| timm_imagenet | swin_s3_small_224.ms_in1k | timm/swin_s3_small_224.ms_in1k | hf_id | image-classification | 0.051 | mit | 2023-03-18 | imagenet_top1=0.8378 |  |  |
| timm_imagenet | pit_b_distilled_224.in1k | timm/pit_b_distilled_224.in1k | hf_id | image-classification | 0.075 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8377 |  |  |
| timm_imagenet | mvitv2_small.fb_in1k | timm/mvitv2_small.fb_in1k | hf_id | image-classification | 0.035 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8377 |  |  |
| timm_imagenet | convformer_s18.sail_in22k_ft_in1k | timm/convformer_s18.sail_in22k_ft_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8377 |  |  |
| timm_imagenet | pvt_v2_b5.in1k | timm/pvt_v2_b5.in1k | hf_id | image-classification | 0.082 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8376 |  |  |
| timm_imagenet | regnetv_064.ra3_in1k | timm/regnetv_064.ra3_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8375 |  |  |
| timm_imagenet | repvit_m2_3.dist_450e_in1k | timm/repvit_m2_3.dist_450e_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8375 |  |  |
| timm_imagenet | xcit_medium_24_p8_224.fb_in1k | timm/xcit_medium_24_p8_224.fb_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8374 |  |  |
| timm_imagenet | twins_svt_large.in1k | timm/twins_svt_large.in1k | hf_id | image-classification | 0.099 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8372 |  |  |
| timm_imagenet | regnety_064.ra3_in1k | timm/regnety_064.ra3_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8372 |  |  |
| timm_imagenet | vit_base_patch16_rope_224.naver_in1k | timm/vit_base_patch16_rope_224.naver_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8371 |  |  |
| timm_imagenet | pvt_v2_b4.in1k | timm/pvt_v2_b4.in1k | hf_id | image-classification | 0.063 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8371 |  |  |
| timm_imagenet | vit_betwixt_patch16_reg4_gap_256.sbb_in1k | timm/vit_betwixt_patch16_reg4_gap_256.sbb_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8371 |  |  |
| timm_imagenet | resnetrs152.tf_in1k | timm/resnetrs152.tf_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8371 |  |  |
| timm_imagenet | convnext_small.fb_in1k | timm/convnext_small.fb_in1k | hf_id | image-classification | 0.05 | apache-2.0 | 2022-12-13 | imagenet_top1=0.837 |  |  |
| timm_imagenet | regnety_160.deit_in1k | timm/regnety_160.deit_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-03-21 | imagenet_top1=0.837 |  |  |
| timm_imagenet | tf_efficientnet_b5.aa_in1k | timm/tf_efficientnet_b5.aa_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-27 | imagenet_top1=0.837 |  |  |
| timm_imagenet | resnet152d.ra2_in1k | timm/resnet152d.ra2_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8368 |  |  |
| timm_imagenet | caformer_s18.sail_in1k | timm/caformer_s18.sail_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8366 |  |  |
| timm_imagenet | nextvit_large.bd_in1k | timm/nextvit_large.bd_in1k | hf_id | image-classification | 0.058 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8365 |  |  |
| timm_imagenet | vit_betwixt_patch16_reg1_gap_256.sbb_in1k | timm/vit_betwixt_patch16_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8365 |  |  |
| timm_imagenet | efficientformerv2_l.snap_dist_in1k | timm/efficientformerv2_l.snap_dist_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8364 |  |  |
| timm_imagenet | coatnet_1_rw_224.sw_in1k | timm/coatnet_1_rw_224.sw_in1k | hf_id | image-classification | 0.042 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8362 |  |  |
| timm_imagenet | swin_base_patch4_window7_224.ms_in1k | timm/swin_base_patch4_window7_224.ms_in1k | hf_id | image-classification | 0.088 | mit | 2023-03-18 | imagenet_top1=0.836 |  |  |
| timm_imagenet | resmlp_big_24_224.fb_distilled_in1k | timm/resmlp_big_24_224.fb_distilled_in1k | hf_id | image-classification | 0.129 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8359 |  |  |
| timm_imagenet | hgnetv2_b3.ssld_stage2_ft_in1k | timm/hgnetv2_b3.ssld_stage2_ft_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8359 |  |  |
| timm_imagenet | inception_next_small.sail_in1k | timm/inception_next_small.sail_in1k | hf_id | image-classification | 0.049 | apache-2.0 | 2023-08-24 | imagenet_top1=0.8358 |  |  |
| timm_imagenet | nest_base_jx.goog_in1k | timm/nest_base_jx.goog_in1k | hf_id | image-classification | 0.068 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8355 |  |  |
| timm_imagenet | repvgg_d2se.rvgg_in1k | timm/repvgg_d2se.rvgg_in1k | hf_id | image-classification | 0.133 | mit | 2023-08-23 | imagenet_top1=0.8355 |  |  |
| timm_imagenet | cs3se_edgenet_x.c2ns_in1k | timm/cs3se_edgenet_x.c2ns_in1k | hf_id | image-classification | 0.051 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8355 |  |  |
| timm_imagenet | repvit_m2_3.dist_300e_in1k | timm/repvit_m2_3.dist_300e_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8352 |  |  |
| timm_imagenet | maxvit_tiny_rw_224.sw_in1k | timm/maxvit_tiny_rw_224.sw_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8352 |  |  |
| timm_imagenet | fasternet_l.in1k | timm/fasternet_l.in1k | hf_id | image-classification | 0.094 | apache-2.0 | 2025-05-26 | imagenet_top1=0.8352 |  |  |
| timm_imagenet | focalnet_small_lrf.ms_in1k | timm/focalnet_small_lrf.ms_in1k | hf_id | image-classification | 0.05 | mit | 2023-03-18 | imagenet_top1=0.8351 |  |  |
| timm_imagenet | naflexvit_base_patch16_par_gap.e300_s576_in1k | timm/naflexvit_base_patch16_par_gap.e300_s576_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2025-06-19 | imagenet_top1=0.8351 |  |  |
| timm_imagenet | fastvit_sa36.apple_in1k | timm/fastvit_sa36.apple_in1k | hf_id | image-classification | 0.032 | other | 2023-08-23 | imagenet_top1=0.835 |  |  |
| timm_imagenet | nextvit_base.bd_in1k | timm/nextvit_base.bd_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2024-02-11 | imagenet_top1=0.835 |  |  |
| timm_imagenet | resnet152.a1h_in1k | timm/resnet152.a1h_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8349 |  |  |
| timm_imagenet | swinv2_cr_small_ns_224.sw_in1k | timm/swinv2_cr_small_ns_224.sw_in1k | hf_id | image-classification | 0.05 | apache-2.0 | 2023-03-18 | imagenet_top1=0.8349 |  |  |
| timm_imagenet | cait_s24_224.fb_dist_in1k | timm/cait_s24_224.fb_dist_in1k | hf_id | image-classification | 0.047 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8348 |  |  |
| timm_imagenet | convnextv2_tiny.fcmae_ft_in1k | timm/convnextv2_tiny.fcmae_ft_in1k | hf_id | image-classification | 0.029 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8348 |  |  |
| timm_imagenet | efficientnet_b4.ra2_in1k | timm/efficientnet_b4.ra2_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8347 |  |  |
| timm_imagenet | dm_nfnet_f0.dm_in1k | timm/dm_nfnet_f0.dm_in1k | hf_id | image-classification | 0.071 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8347 |  |  |
| timm_imagenet | naflexvit_base_patch16_parfac_gap.e300_s576_in1k | timm/naflexvit_base_patch16_parfac_gap.e300_s576_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2025-06-19 | imagenet_top1=0.8347 |  |  |
| timm_imagenet | vit_medium_patch16_reg4_gap_256.sbb_in1k | timm/vit_medium_patch16_reg4_gap_256.sbb_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8347 |  |  |
| timm_imagenet | vit_medium_patch16_reg1_gap_256.sbb_in1k | timm/vit_medium_patch16_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8346 |  |  |
| timm_imagenet | mambaout_tiny.in1k | timm/mambaout_tiny.in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8345 |  |  |
| timm_imagenet | hgnetv2_b4.ssld_stage1_in22k_in1k | timm/hgnetv2_b4.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8345 |  |  |
| timm_imagenet | efficientvit_b3.r224_in1k | timm/efficientvit_b3.r224_in1k | hf_id | image-classification | 0.049 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8344 |  |  |
| timm_imagenet | deit3_small_patch16_384.fb_in1k | timm/deit3_small_patch16_384.fb_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8343 |  |  |
| timm_imagenet | mobilevitv2_200.cvnets_in22k_ft_in1k_384 | timm/mobilevitv2_200.cvnets_in22k_ft_in1k_384 | hf_id | image-classification | 0.018 | other | 2023-04-24 | imagenet_top1=0.8343 |  |  |
| timm_imagenet | focalnet_small_srf.ms_in1k | timm/focalnet_small_srf.ms_in1k | hf_id | image-classification | 0.05 | mit | 2023-03-18 | imagenet_top1=0.8343 |  |  |
| timm_imagenet | maxvit_tiny_tf_224.in1k | timm/maxvit_tiny_tf_224.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2022-12-02 | imagenet_top1=0.8343 |  |  |
| timm_imagenet | sequencer2d_l.in1k | timm/sequencer2d_l.in1k | hf_id | image-classification | 0.054 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8341 |  |  |
| timm_imagenet | efficientformer_l7.snap_dist_in1k | timm/efficientformer_l7.snap_dist_in1k | hf_id | image-classification | 0.082 | apache-2.0 | 2023-02-03 | imagenet_top1=0.834 |  |  |
| timm_imagenet | deit_base_distilled_patch16_224.fb_in1k | timm/deit_base_distilled_patch16_224.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8338 |  |  |
| timm_imagenet | fastvit_sa24.apple_dist_in1k | timm/fastvit_sa24.apple_dist_in1k | hf_id | image-classification | 0.022 | other | 2023-08-23 | imagenet_top1=0.8337 |  |  |
| timm_imagenet | convnextv2_nano.fcmae_ft_in22k_in1k_384 | timm/convnextv2_nano.fcmae_ft_in22k_in1k_384 | hf_id | image-classification | 0.016 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8337 |  |  |
| timm_imagenet | vit_base_patch32_384.augreg_in21k_ft_in1k | timm/vit_base_patch32_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8336 |  |  |
| timm_imagenet | xcit_small_12_p8_224.fb_in1k | timm/xcit_small_12_p8_224.fb_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8335 |  |  |
| timm_imagenet | xcit_small_12_p16_224.fb_dist_in1k | timm/xcit_small_12_p16_224.fb_dist_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8335 |  |  |
| timm_imagenet | coatnet_rmlp_1_rw_224.sw_in1k | timm/coatnet_rmlp_1_rw_224.sw_in1k | hf_id | image-classification | 0.042 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8335 |  |  |
| timm_imagenet | resnext101_32x16d.fb_swsl_ig1b_ft_in1k | timm/resnext101_32x16d.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.194 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8334 |  |  |
| timm_imagenet | convnext_nano.r384_in12k_ft_in1k | timm/convnext_nano.r384_in12k_ft_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2024-12-31 | imagenet_top1=0.8333 |  |  |
| timm_imagenet | swin_small_patch4_window7_224.ms_in22k_ft_in1k | timm/swin_small_patch4_window7_224.ms_in22k_ft_in1k | hf_id | image-classification | 0.05 | mit | 2023-03-18 | imagenet_top1=0.8333 |  |  |
| timm_imagenet | regnety_320.seer_ft_in1k | timm/regnety_320.seer_ft_in1k | hf_id | image-classification | 0.145 | other | 2023-03-21 | imagenet_top1=0.8332 |  |  |
| timm_imagenet | ese_vovnet57b.ra4_e3600_r256_in1k | timm/ese_vovnet57b.ra4_e3600_r256_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2025-01-17 | imagenet_top1=0.833 |  |  |
| timm_imagenet | resnext101_32x4d.fb_swsl_ig1b_ft_in1k | timm/resnext101_32x4d.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.044 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8327 |  |  |
| timm_imagenet | tiny_vit_21m_224.in1k | timm/tiny_vit_21m_224.in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-09-01 | imagenet_top1=0.8327 |  |  |
| timm_imagenet | tf_efficientnet_b4.ap_in1k | timm/tf_efficientnet_b4.ap_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8325 |  |  |
| timm_imagenet | tiny_vit_11m_224.dist_in22k_ft_in1k | timm/tiny_vit_11m_224.dist_in22k_ft_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-09-01 | imagenet_top1=0.8323 |  |  |
| timm_imagenet | swin_small_patch4_window7_224.ms_in1k | timm/swin_small_patch4_window7_224.ms_in1k | hf_id | image-classification | 0.05 | mit | 2023-03-18 | imagenet_top1=0.8323 |  |  |
| timm_imagenet | regnetv_040.ra3_in1k | timm/regnetv_040.ra3_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-03-21 | imagenet_top1=0.832 |  |  |
| timm_imagenet | xception65.ra3_in1k | timm/xception65.ra3_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8319 |  |  |
| timm_imagenet | tf_efficientnet_b5.in1k | timm/tf_efficientnet_b5.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-27 | imagenet_top1=0.8317 |  |  |
| timm_imagenet | regnety_320.tv2_in1k | timm/regnety_320.tv2_in1k | hf_id | image-classification | 0.145 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8317 |  |  |
| timm_imagenet | rexnetr_200.sw_in12k_ft_in1k | timm/rexnetr_200.sw_in12k_ft_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-03-20 | imagenet_top1=0.8316 |  |  |
| timm_imagenet | xception65p.ra3_in1k | timm/xception65p.ra3_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8316 |  |  |
| timm_imagenet | twins_pcpvt_large.in1k | timm/twins_pcpvt_large.in1k | hf_id | image-classification | 0.061 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8316 |  |  |
| timm_imagenet | resnext101_64x4d.c1_in1k | timm/resnext101_64x4d.c1_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8316 |  |  |
| timm_imagenet | nest_small_jx.goog_in1k | timm/nest_small_jx.goog_in1k | hf_id | image-classification | 0.038 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8313 |  |  |
| timm_imagenet | swinv2_cr_small_224.sw_in1k | timm/swinv2_cr_small_224.sw_in1k | hf_id | image-classification | 0.05 | apache-2.0 | 2023-03-18 | imagenet_top1=0.8313 |  |  |
| timm_imagenet | twins_svt_base.in1k | timm/twins_svt_base.in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8312 |  |  |
| timm_imagenet | pvt_v2_b3.in1k | timm/pvt_v2_b3.in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8312 |  |  |
| timm_imagenet | hgnetv2_b3.ssld_stage1_in22k_in1k | timm/hgnetv2_b3.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8312 |  |  |
| timm_imagenet | deit_base_patch16_384.fb_in1k | timm/deit_base_patch16_384.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8311 |  |  |
| timm_imagenet | maxxvitv2_nano_rw_256.sw_in1k | timm/maxxvitv2_nano_rw_256.sw_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8311 |  |  |
| timm_imagenet | deit3_medium_patch16_224.fb_in1k | timm/deit3_medium_patch16_224.fb_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8309 |  |  |
| timm_imagenet | tresnet_m.miil_in21k_ft_in1k | timm/tresnet_m.miil_in21k_ft_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8309 |  |  |
| timm_imagenet | deit3_small_patch16_224.fb_in22k_ft_in1k | timm/deit3_small_patch16_224.fb_in22k_ft_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8308 |  |  |
| timm_imagenet | efficientvit_b2.r288_in1k | timm/efficientvit_b2.r288_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8308 |  |  |
| timm_imagenet | tresnet_xl.miil_in1k_448 | timm/tresnet_xl.miil_in1k_448 | hf_id | image-classification | 0.079 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8307 |  |  |
| timm_imagenet | regnety_040.ra3_in1k | timm/regnety_040.ra3_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8305 |  |  |
| timm_imagenet | tf_efficientnet_b4.aa_in1k | timm/tf_efficientnet_b4.aa_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8304 |  |  |
| timm_imagenet | maxxvit_rmlp_nano_rw_256.sw_in1k | timm/maxxvit_rmlp_nano_rw_256.sw_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8304 |  |  |
| timm_imagenet | resnet101d.ra2_in1k | timm/resnet101d.ra2_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8302 |  |  |
| timm_imagenet | ecaresnet101d.miil_in1k | timm/ecaresnet101d.miil_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8301 |  |  |
| timm_imagenet | resnetv2_101.a1h_in1k | timm/resnetv2_101.a1h_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-03-22 | imagenet_top1=0.83 |  |  |
| timm_imagenet | mobilenetv4_hybrid_medium.e200_r256_in12k_ft_in1k | timm/mobilenetv4_hybrid_medium.e200_r256_in12k_ft_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2024-07-25 | imagenet_top1=0.83 |  |  |
| timm_imagenet | swiftformer_l3.dist_in1k | timm/swiftformer_l3.dist_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2025-05-26 | imagenet_top1=0.8299 |  |  |
| timm_imagenet | maxvit_rmlp_nano_rw_256.sw_in1k | timm/maxvit_rmlp_nano_rw_256.sw_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8298 |  |  |
| timm_imagenet | resnext101_64x4d.tv_in1k | timm/resnext101_64x4d.tv_in1k | hf_id | image-classification | 0.084 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8298 |  |  |
| timm_imagenet | convformer_s18.sail_in1k | timm/convformer_s18.sail_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8297 |  |  |
| timm_imagenet | maxvit_nano_rw_256.sw_in1k | timm/maxvit_nano_rw_256.sw_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8293 |  |  |
| timm_imagenet | mobilevitv2_175.cvnets_in22k_ft_in1k_384 | timm/mobilevitv2_175.cvnets_in22k_ft_in1k_384 | hf_id | image-classification | 0.014 | other | 2023-04-24 | imagenet_top1=0.8292 |  |  |
| timm_imagenet | resnetv2_152x2_bit.goog_teacher_in21k_ft_in1k | timm/resnetv2_152x2_bit.goog_teacher_in21k_ft_in1k | hf_id | image-classification | 0.236 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8292 |  |  |
| timm_imagenet | resnest101e.in1k | timm/resnest101e.in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8292 |  |  |
| timm_imagenet | convnext_tiny.fb_in22k_ft_in1k | timm/convnext_tiny.fb_in22k_ft_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2022-12-13 | imagenet_top1=0.829 |  |  |
| timm_imagenet | xcit_large_24_p16_224.fb_in1k | timm/xcit_large_24_p16_224.fb_in1k | hf_id | image-classification | 0.189 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8289 |  |  |
| timm_imagenet | convnext_nano.in12k_ft_in1k | timm/convnext_nano.in12k_ft_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8288 |  |  |
| timm_imagenet | tnt_b_patch16_224.in1k | timm/tnt_b_patch16_224.in1k | hf_id | image-classification | 0.065 | apache-2.0 | 2025-05-14 | imagenet_top1=0.8286 |  |  |
| timm_imagenet | fasternet_m.in1k | timm/fasternet_m.in1k | hf_id | image-classification | 0.054 | apache-2.0 | 2025-05-26 | imagenet_top1=0.8285 |  |  |
| timm_imagenet | sequencer2d_m.in1k | timm/sequencer2d_m.in1k | hf_id | image-classification | 0.038 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8284 |  |  |
| timm_imagenet | resnext101_32x8d.tv2_in1k | timm/resnext101_32x8d.tv2_in1k | hf_id | image-classification | 0.089 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8283 |  |  |
| timm_imagenet | swinv2_tiny_window16_256.ms_in1k | timm/swinv2_tiny_window16_256.ms_in1k | hf_id | image-classification | 0.03 | mit | 2023-03-18 | imagenet_top1=0.8283 |  |  |
| timm_imagenet | hiera_tiny_224.mae_in1k_ft_in1k | timm/hiera_tiny_224.mae_in1k_ft_in1k | hf_id | image-classification | 0.028 | cc-by-nc-4.0 | 2024-05-13 | imagenet_top1=0.8283 |  |  |
| timm_imagenet | regnetx_320.tv2_in1k | timm/regnetx_320.tv2_in1k | hf_id | image-classification | 0.108 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8282 |  |  |
| timm_imagenet | resnetv2_50x1_bit.goog_distilled_in1k | timm/resnetv2_50x1_bit.goog_distilled_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8282 |  |  |
| timm_imagenet | pnasnet5large.tf_in1k | timm/pnasnet5large.tf_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8281 |  |  |
| timm_imagenet | resnet101.a1h_in1k | timm/resnet101.a1h_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.828 |  |  |
| timm_imagenet | rexnet_300.nav_in1k | timm/rexnet_300.nav_in1k | hf_id | image-classification | 0.035 | mit | 2023-03-20 | imagenet_top1=0.8278 |  |  |
| timm_imagenet | mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k | timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2024-11-22 | imagenet_top1=0.8278 |  |  |
| timm_imagenet | nfnet_l0.ra2_in1k | timm/nfnet_l0.ra2_in1k | hf_id | image-classification | 0.035 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8277 |  |  |
| timm_imagenet | vit_relpos_base_patch16_clsgap_224.sw_in1k | timm/vit_relpos_base_patch16_clsgap_224.sw_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8276 |  |  |
| timm_imagenet | resnet152.a1_in1k | timm/resnet152.a1_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8274 |  |  |
| timm_imagenet | cs3edgenet_x.c2_in1k | timm/cs3edgenet_x.c2_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8273 |  |  |
| timm_imagenet | regnety_032.ra_in1k | timm/regnety_032.ra_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-03-21 | imagenet_top1=0.8272 |  |  |
| timm_imagenet | twins_pcpvt_base.in1k | timm/twins_pcpvt_base.in1k | hf_id | image-classification | 0.044 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8272 |  |  |
| timm_imagenet | resnext101_32x8d.fb_wsl_ig1b_ft_in1k | timm/resnext101_32x8d.fb_wsl_ig1b_ft_in1k | hf_id | image-classification | 0.089 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8272 |  |  |
| timm_imagenet | efficientvit_b2.r256_in1k | timm/efficientvit_b2.r256_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8271 |  |  |
| timm_imagenet | fastvit_sa24.apple_in1k | timm/fastvit_sa24.apple_in1k | hf_id | image-classification | 0.022 | other | 2023-08-23 | imagenet_top1=0.8271 |  |  |
| timm_imagenet | davit_tiny.msft_in1k | timm/davit_tiny.msft_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-01-27 | imagenet_top1=0.8269 |  |  |
| timm_imagenet | convnext_tiny.fb_in1k | timm/convnext_tiny.fb_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8269 |  |  |
| timm_imagenet | mobilenetv4_conv_large.e500_r256_in1k | timm/mobilenetv4_conv_large.e500_r256_in1k | hf_id | image-classification | 0.033 | apache-2.0 | 2024-06-12 | imagenet_top1=0.8267 |  |  |
| timm_imagenet | regnetz_c16.ra3_in1k | timm/regnetz_c16.ra3_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8266 |  |  |
| timm_imagenet | regnetz_c16_evos.ch_in1k | timm/regnetz_c16_evos.ch_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8266 |  |  |
| timm_imagenet | resnetaa50d.sw_in12k_ft_in1k | timm/resnetaa50d.sw_in12k_ft_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8266 |  |  |
| timm_imagenet | cs3sedarknet_x.c2ns_in1k | timm/cs3sedarknet_x.c2ns_in1k | hf_id | image-classification | 0.035 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8265 |  |  |
| timm_imagenet | regnety_160.tv2_in1k | timm/regnety_160.tv2_in1k | hf_id | image-classification | 0.084 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8265 |  |  |
| timm_imagenet | nasnetalarge.tf_in1k | timm/nasnetalarge.tf_in1k | hf_id | image-classification | 0.089 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8264 |  |  |
| timm_imagenet | tf_efficientnetv2_b3.in21k_ft_in1k | timm/tf_efficientnetv2_b3.in21k_ft_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8263 |  |  |
| timm_imagenet | xcit_medium_24_p16_224.fb_in1k | timm/xcit_medium_24_p16_224.fb_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8263 |  |  |
| timm_imagenet | nextvit_small.bd_in1k | timm/nextvit_small.bd_in1k | hf_id | image-classification | 0.032 | apache-2.0 | 2024-02-11 | imagenet_top1=0.8263 |  |  |
| timm_imagenet | vit_base_patch32_clip_224.laion2b_ft_in1k | timm/vit_base_patch32_clip_224.laion2b_ft_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-11-01 | imagenet_top1=0.8261 |  |  |
| timm_imagenet | resnet152.a2_in1k | timm/resnet152.a2_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8261 |  |  |
| timm_imagenet | poolformerv2_m48.sail_in1k | timm/poolformerv2_m48.sail_in1k | hf_id | image-classification | 0.073 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8261 |  |  |
| timm_imagenet | convnext_tiny_hnf.a2h_in1k | timm/convnext_tiny_hnf.a2h_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8261 |  |  |
| timm_imagenet | mobilevitv2_150.cvnets_in22k_ft_in1k_384 | timm/mobilevitv2_150.cvnets_in22k_ft_in1k_384 | hf_id | image-classification | 0.011 | other | 2023-04-24 | imagenet_top1=0.8261 |  |  |
| timm_imagenet | levit_384.fb_dist_in1k | timm/levit_384.fb_dist_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-02-03 | imagenet_top1=0.826 |  |  |
| timm_imagenet | levit_conv_384.fb_dist_in1k | timm/levit_conv_384.fb_dist_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2023-02-03 | imagenet_top1=0.826 |  |  |
| timm_imagenet | tf_efficientnet_b4.in1k | timm/tf_efficientnet_b4.in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2023-04-27 | imagenet_top1=0.826 |  |  |
| timm_imagenet | eca_nfnet_l0.ra2_in1k | timm/eca_nfnet_l0.ra2_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8259 |  |  |
| timm_imagenet | xcit_small_24_p16_224.fb_in1k | timm/xcit_small_24_p16_224.fb_in1k | hf_id | image-classification | 0.048 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8259 |  |  |
| timm_imagenet | regnety_080_tv.tv2_in1k | timm/regnety_080_tv.tv2_in1k | hf_id | image-classification | 0.039 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8258 |  |  |
| timm_imagenet | xcit_tiny_24_p16_384.fb_dist_in1k | timm/xcit_tiny_24_p16_384.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8258 |  |  |
| timm_imagenet | xcit_tiny_24_p8_224.fb_dist_in1k | timm/xcit_tiny_24_p8_224.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8258 |  |  |
| timm_imagenet | flexivit_small.1200ep_in1k | timm/flexivit_small.1200ep_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8258 |  |  |
| timm_imagenet | regnetx_160.tv2_in1k | timm/regnetx_160.tv2_in1k | hf_id | image-classification | 0.054 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8257 |  |  |
| timm_imagenet | efficientformer_l3.snap_dist_in1k | timm/efficientformer_l3.snap_dist_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8256 |  |  |
| timm_imagenet | vit_relpos_medium_patch16_cls_224.sw_in1k | timm/vit_relpos_medium_patch16_cls_224.sw_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8256 |  |  |
| timm_imagenet | resnet61q.ra2_in1k | timm/resnet61q.ra2_in1k | hf_id | image-classification | 0.037 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8253 |  |  |
| timm_imagenet | hgnet_tiny.ssld_in1k | timm/hgnet_tiny.ssld_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8253 |  |  |
| timm_imagenet | vit_little_patch16_reg4_gap_256.sbb_in1k | timm/vit_little_patch16_reg4_gap_256.sbb_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8252 |  |  |
| timm_imagenet | repvit_m1_5.dist_450e_in1k | timm/repvit_m1_5.dist_450e_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8252 |  |  |
| timm_imagenet | wide_resnet101_2.tv2_in1k | timm/wide_resnet101_2.tv2_in1k | hf_id | image-classification | 0.127 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8251 |  |  |
| timm_imagenet | inception_next_tiny.sail_in1k | timm/inception_next_tiny.sail_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-08-24 | imagenet_top1=0.8251 |  |  |
| timm_imagenet | mobilenetv4_hybrid_medium.ix_e550_r256_in1k | timm/mobilenetv4_hybrid_medium.ix_e550_r256_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2024-06-24 | imagenet_top1=0.825 |  |  |
| timm_imagenet | crossvit_18_dagger_240.in1k | timm/crossvit_18_dagger_240.in1k | hf_id | image-classification | 0.044 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8249 |  |  |
| timm_imagenet | convnextv2_nano.fcmae_ft_in1k | timm/convnextv2_nano.fcmae_ft_in1k | hf_id | image-classification | 0.016 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8249 |  |  |
| timm_imagenet | gc_efficientnetv2_rw_t.agc_in1k | timm/gc_efficientnetv2_rw_t.agc_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8249 |  |  |
| timm_imagenet | vit_relpos_base_patch16_224.sw_in1k | timm/vit_relpos_base_patch16_224.sw_in1k | hf_id | image-classification | 0.086 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8248 |  |  |
| timm_imagenet | vit_relpos_medium_patch16_224.sw_in1k | timm/vit_relpos_medium_patch16_224.sw_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8246 |  |  |
| timm_imagenet | poolformer_m48.sail_in1k | timm/poolformer_m48.sail_in1k | hf_id | image-classification | 0.073 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8246 |  |  |
| timm_imagenet | pit_b_224.in1k | timm/pit_b_224.in1k | hf_id | image-classification | 0.074 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8246 |  |  |
| timm_imagenet | tf_efficientnet_b2.ns_jft_in1k | timm/tf_efficientnet_b2.ns_jft_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8241 |  |  |
| timm_imagenet | mvitv2_tiny.fb_in1k | timm/mvitv2_tiny.fb_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8241 |  |  |
| timm_imagenet | xcit_tiny_12_p8_384.fb_dist_in1k | timm/xcit_tiny_12_p8_384.fb_dist_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8239 |  |  |
| timm_imagenet | coatnet_bn_0_rw_224.sw_in1k | timm/coatnet_bn_0_rw_224.sw_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8239 |  |  |
| timm_imagenet | crossvit_18_240.in1k | timm/crossvit_18_240.in1k | hf_id | image-classification | 0.043 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8239 |  |  |
| timm_imagenet | flexivit_small.600ep_in1k | timm/flexivit_small.600ep_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8239 |  |  |
| timm_imagenet | repvit_m1_5.dist_300e_in1k | timm/repvit_m1_5.dist_300e_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8238 |  |  |
| timm_imagenet | ecaresnet50t.ra2_in1k | timm/ecaresnet50t.ra2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8237 |  |  |
| timm_imagenet | hgnetv2_b2.ssld_stage2_ft_in1k | timm/hgnetv2_b2.ssld_stage2_ft_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8236 |  |  |
| timm_imagenet | resnet51q.ra2_in1k | timm/resnet51q.ra2_in1k | hf_id | image-classification | 0.036 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8236 |  |  |
| timm_imagenet | efficientnetv2_rw_t.ra2_in1k | timm/efficientnetv2_rw_t.ra2_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8235 |  |  |
| timm_imagenet | sequencer2d_s.in1k | timm/sequencer2d_s.in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8234 |  |  |
| timm_imagenet | resnetv2_101x1_bit.goog_in21k_ft_in1k | timm/resnetv2_101x1_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8233 |  |  |
| timm_imagenet | resnet101.a1_in1k | timm/resnet101.a1_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8233 |  |  |
| timm_imagenet | mobilevitv2_200.cvnets_in22k_ft_in1k | timm/mobilevitv2_200.cvnets_in22k_ft_in1k | hf_id | image-classification | 0.018 | other | 2023-04-24 | imagenet_top1=0.8232 |  |  |
| timm_imagenet | vit_relpos_medium_patch16_rpn_224.sw_in1k | timm/vit_relpos_medium_patch16_rpn_224.sw_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8231 |  |  |
| timm_imagenet | mixer_b16_224.miil_in21k_ft_in1k | timm/mixer_b16_224.miil_in21k_ft_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8231 |  |  |
| timm_imagenet | crossvit_15_dagger_240.in1k | timm/crossvit_15_dagger_240.in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-24 | imagenet_top1=0.823 |  |  |
| timm_imagenet | convit_base.fb_in1k | timm/convit_base.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-04-24 | imagenet_top1=0.823 |  |  |
| timm_imagenet | resnet152.tv2_in1k | timm/resnet152.tv2_in1k | hf_id | image-classification | 0.06 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8229 |  |  |
| timm_imagenet | resnetrs101.tf_in1k | timm/resnetrs101.tf_in1k | hf_id | image-classification | 0.064 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8229 |  |  |
| timm_imagenet | tresnet_l.miil_in1k_448 | timm/tresnet_l.miil_in1k_448 | hf_id | image-classification | 0.056 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8228 |  |  |
| timm_imagenet | wide_resnet50_2.racm_in1k | timm/wide_resnet50_2.racm_in1k | hf_id | image-classification | 0.069 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8226 |  |  |
| timm_imagenet | vit_srelpos_medium_patch16_224.sw_in1k | timm/vit_srelpos_medium_patch16_224.sw_in1k | hf_id | image-classification | 0.039 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8226 |  |  |
| timm_imagenet | cs3darknet_x.c2ns_in1k | timm/cs3darknet_x.c2ns_in1k | hf_id | image-classification | 0.035 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8223 |  |  |
| timm_imagenet | hgnet_small.paddle_in1k | timm/hgnet_small.paddle_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8222 |  |  |
| timm_imagenet | vit_base_patch16_rpn_224.sw_in1k | timm/vit_base_patch16_rpn_224.sw_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8222 |  |  |
| timm_imagenet | resnet101.a2_in1k | timm/resnet101.a2_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8222 |  |  |
| timm_imagenet | poolformerv2_m36.sail_in1k | timm/poolformerv2_m36.sail_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8221 |  |  |
| timm_imagenet | crossvit_base_240.in1k | timm/crossvit_base_240.in1k | hf_id | image-classification | 0.105 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8221 |  |  |
| timm_imagenet | cait_xxs36_384.fb_dist_in1k | timm/cait_xxs36_384.fb_dist_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-13 | imagenet_top1=0.822 |  |  |
| timm_imagenet | pvt_v2_b2_li.in1k | timm/pvt_v2_b2_li.in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-04-25 | imagenet_top1=0.822 |  |  |
| timm_imagenet | seresnext50_32x4d.racm_in1k | timm/seresnext50_32x4d.racm_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8219 |  |  |
| timm_imagenet | focalnet_tiny_lrf.ms_in1k | timm/focalnet_tiny_lrf.ms_in1k | hf_id | image-classification | 0.029 | mit | 2023-03-18 | imagenet_top1=0.8217 |  |  |
| timm_imagenet | flexivit_small.300ep_in1k | timm/flexivit_small.300ep_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8217 |  |  |
| timm_imagenet | resnext50_32x4d.fb_swsl_ig1b_ft_in1k | timm/resnext50_32x4d.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.025 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8216 |  |  |
| timm_imagenet | efficientvit_b2.r224_in1k | timm/efficientvit_b2.r224_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8216 |  |  |
| timm_imagenet | efficientformerv2_s2.snap_dist_in1k | timm/efficientformerv2_s2.snap_dist_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8216 |  |  |
| timm_imagenet | focalnet_tiny_srf.ms_in1k | timm/focalnet_tiny_srf.ms_in1k | hf_id | image-classification | 0.028 | mit | 2023-03-18 | imagenet_top1=0.8215 |  |  |
| timm_imagenet | swin_s3_tiny_224.ms_in1k | timm/swin_s3_tiny_224.ms_in1k | hf_id | image-classification | 0.029 | mit | 2023-03-18 | imagenet_top1=0.8213 |  |  |
| timm_imagenet | ecaresnet50t.a1_in1k | timm/ecaresnet50t.a1_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8211 |  |  |
| timm_imagenet | poolformer_m36.sail_in1k | timm/poolformer_m36.sail_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-05-05 | imagenet_top1=0.821 |  |  |
| timm_imagenet | visformer_small.in1k | timm/visformer_small.in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8209 |  |  |
| timm_imagenet | halo2botnet50ts_256.a1h_in1k | timm/halo2botnet50ts_256.a1h_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8208 |  |  |
| timm_imagenet | coatnet_rmlp_nano_rw_224.sw_in1k | timm/coatnet_rmlp_nano_rw_224.sw_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8206 |  |  |
| timm_imagenet | pvt_v2_b2.in1k | timm/pvt_v2_b2.in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8206 |  |  |
| timm_imagenet | tresnet_xl.miil_in1k | timm/tresnet_xl.miil_in1k | hf_id | image-classification | 0.079 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8206 |  |  |
| timm_imagenet | hrnet_w18_ssld.paddle_in1k | timm/hrnet_w18_ssld.paddle_in1k | hf_id | image-classification | 0.021 | mit | 2023-04-24 | imagenet_top1=0.8205 |  |  |
| timm_imagenet | fbnetv3_g.ra2_in1k | timm/fbnetv3_g.ra2_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2022-12-16 | imagenet_top1=0.8203 |  |  |
| timm_imagenet | resnetv2_50d_evos.ah_in1k | timm/resnetv2_50d_evos.ah_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8202 |  |  |
| timm_imagenet | ecaresnet101d_pruned.miil_in1k | timm/ecaresnet101d_pruned.miil_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8202 |  |  |
| timm_imagenet | resnext50_32x4d.a1h_in1k | timm/resnext50_32x4d.a1h_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8202 |  |  |
| timm_imagenet | coatnext_nano_rw_224.sw_in1k | timm/coatnext_nano_rw_224.sw_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-01-20 | imagenet_top1=0.82 |  |  |
| timm_imagenet | xcit_small_12_p16_224.fb_in1k | timm/xcit_small_12_p16_224.fb_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8198 |  |  |
| timm_imagenet | deit_base_patch16_224.fb_in1k | timm/deit_base_patch16_224.fb_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8198 |  |  |
| timm_imagenet | xception41p.ra3_in1k | timm/xception41p.ra3_in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8198 |  |  |
| timm_imagenet | resnetv2_50d_gn.ah_in1k | timm/resnetv2_50d_gn.ah_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8196 |  |  |
| timm_imagenet | tf_efficientnetv2_b3.in1k | timm/tf_efficientnetv2_b3.in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8196 |  |  |
| timm_imagenet | mobilevitv2_175.cvnets_in22k_ft_in1k | timm/mobilevitv2_175.cvnets_in22k_ft_in1k | hf_id | image-classification | 0.014 | other | 2023-04-24 | imagenet_top1=0.8195 |  |  |
| timm_imagenet | vit_base_patch32_clip_224.openai_ft_in1k | timm/vit_base_patch32_clip_224.openai_ft_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-11-10 | imagenet_top1=0.8194 |  |  |
| timm_imagenet | resnet101.tv2_in1k | timm/resnet101.tv2_in1k | hf_id | image-classification | 0.045 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8191 |  |  |
| timm_imagenet | xcit_tiny_24_p8_224.fb_in1k | timm/xcit_tiny_24_p8_224.fb_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8189 |  |  |
| timm_imagenet | resnext101_32x16d.fb_ssl_yfcc100m_ft_in1k | timm/resnext101_32x16d.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.194 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8186 |  |  |
| timm_imagenet | vit_small_r26_s32_224.augreg_in21k_ft_in1k | timm/vit_small_r26_s32_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.036 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8186 |  |  |
| timm_imagenet | tf_efficientnet_b3.ap_in1k | timm/tf_efficientnet_b3.ap_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8184 |  |  |
| timm_imagenet | resnet50d.ra4_e3600_r224_in1k | timm/resnet50d.ra4_e3600_r224_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2024-08-16 | imagenet_top1=0.8184 |  |  |
| timm_imagenet | fastvit_sa12.apple_dist_in1k | timm/fastvit_sa12.apple_dist_in1k | hf_id | image-classification | 0.012 | other | 2023-08-23 | imagenet_top1=0.8184 |  |  |
| timm_imagenet | mobilenetv3_large_150d.ra4_e3600_r256_in1k | timm/mobilenetv3_large_150d.ra4_e3600_r256_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2024-09-02 | imagenet_top1=0.8183 |  |  |
| timm_imagenet | pit_s_distilled_224.in1k | timm/pit_s_distilled_224.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8183 |  |  |
| timm_imagenet | swinv2_tiny_window8_256.ms_in1k | timm/swinv2_tiny_window8_256.ms_in1k | hf_id | image-classification | 0.029 | mit | 2023-03-18 | imagenet_top1=0.8182 |  |  |
| timm_imagenet | swinv2_cr_tiny_ns_224.sw_in1k | timm/swinv2_cr_tiny_ns_224.sw_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-03-18 | imagenet_top1=0.818 |  |  |
| timm_imagenet | regnety_032.tv2_in1k | timm/regnety_032.tv2_in1k | hf_id | image-classification | 0.02 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8179 |  |  |
| timm_imagenet | cs3sedarknet_l.c2ns_in1k | timm/cs3sedarknet_l.c2ns_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8177 |  |  |
| timm_imagenet | tresnet_m.miil_in1k_448 | timm/tresnet_m.miil_in1k_448 | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8171 |  |  |
| timm_imagenet | coatnet_nano_rw_224.sw_in1k | timm/coatnet_nano_rw_224.sw_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-01-20 | imagenet_top1=0.817 |  |  |
| timm_imagenet | twins_svt_small.in1k | timm/twins_svt_small.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8169 |  |  |
| timm_imagenet | ecaresnet50t.a2_in1k | timm/ecaresnet50t.a2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8168 |  |  |
| timm_imagenet | ecaresnet50d.miil_in1k | timm/ecaresnet50d.miil_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8165 |  |  |
| timm_imagenet | tf_efficientnet_b3.aa_in1k | timm/tf_efficientnet_b3.aa_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8165 |  |  |
| timm_imagenet | halonet50ts.a1h_in1k | timm/halonet50ts.a1h_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8164 |  |  |
| timm_imagenet | rexnet_200.nav_in1k | timm/rexnet_200.nav_in1k | hf_id | image-classification | 0.016 | mit | 2023-03-20 | imagenet_top1=0.8164 |  |  |
| timm_imagenet | resnext101_32x8d.fb_ssl_yfcc100m_ft_in1k | timm/resnext101_32x8d.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.089 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8162 |  |  |
| timm_imagenet | resnetaa50.a1h_in1k | timm/resnetaa50.a1h_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8162 |  |  |
| timm_imagenet | wide_resnet50_2.tv2_in1k | timm/wide_resnet50_2.tv2_in1k | hf_id | image-classification | 0.069 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8161 |  |  |
| timm_imagenet | convnext_nano_ols.d1h_in1k | timm/convnext_nano_ols.d1h_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8161 |  |  |
| timm_imagenet | poolformerv2_s36.sail_in1k | timm/poolformerv2_s36.sail_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8158 |  |  |
| timm_imagenet | regnetx_080.tv2_in1k | timm/regnetx_080.tv2_in1k | hf_id | image-classification | 0.04 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8155 |  |  |
| timm_imagenet | lamhalobotnet50ts_256.a1h_in1k | timm/lamhalobotnet50ts_256.a1h_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8155 |  |  |
| timm_imagenet | tiny_vit_11m_224.in1k | timm/tiny_vit_11m_224.in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-09-01 | imagenet_top1=0.8154 |  |  |
| timm_imagenet | crossvit_15_240.in1k | timm/crossvit_15_240.in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8152 |  |  |
| timm_imagenet | tnt_s_legacy_patch16_224.in1k | timm/tnt_s_legacy_patch16_224.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2025-05-14 | imagenet_top1=0.8151 |  |  |
| timm_imagenet | vit_large_patch32_384.orig_in21k_ft_in1k | timm/vit_large_patch32_384.orig_in21k_ft_in1k | hf_id | image-classification | 0.307 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8151 |  |  |
| timm_imagenet | tnt_s_patch16_224.in1k | timm/tnt_s_patch16_224.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2025-05-14 | imagenet_top1=0.8151 |  |  |
| timm_imagenet | levit_conv_256.fb_dist_in1k | timm/levit_conv_256.fb_dist_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2023-02-03 | imagenet_top1=0.8151 |  |  |
| timm_imagenet | tresnet_l.miil_in1k | timm/tresnet_l.miil_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-04-21 | imagenet_top1=0.815 |  |  |
| timm_imagenet | repvit_m3.dist_in1k | timm/repvit_m3.dist_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-08-25 | imagenet_top1=0.8149 |  |  |
| timm_imagenet | resnext50_32x4d.a1_in1k | timm/resnext50_32x4d.a1_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8148 |  |  |
| timm_imagenet | vit_relpos_small_patch16_224.sw_in1k | timm/vit_relpos_small_patch16_224.sw_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8148 |  |  |
| timm_imagenet | convnext_nano.d1h_in1k | timm/convnext_nano.d1h_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8147 |  |  |
| timm_imagenet | mobilevitv2_150.cvnets_in22k_ft_in1k | timm/mobilevitv2_150.cvnets_in22k_ft_in1k | hf_id | image-classification | 0.011 | other | 2023-04-24 | imagenet_top1=0.8147 |  |  |
| timm_imagenet | resnet50d.a1_in1k | timm/resnet50d.a1_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8147 |  |  |
| timm_imagenet | gcresnet50t.ra2_in1k | timm/gcresnet50t.ra2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8146 |  |  |
| timm_imagenet | hgnetv2_b2.ssld_stage1_in22k_in1k | timm/hgnetv2_b2.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8146 |  |  |
| timm_imagenet | efficientnet_b1.ra4_e3600_r240_in1k | timm/efficientnet_b1.ra4_e3600_r240_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2024-08-16 | imagenet_top1=0.8144 |  |  |
| timm_imagenet | ecaresnetlight.miil_in1k | timm/ecaresnetlight.miil_in1k | hf_id | image-classification | 0.03 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8143 |  |  |
| timm_imagenet | nest_tiny_jx.goog_in1k | timm/nest_tiny_jx.goog_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8143 |  |  |
| timm_imagenet | poolformer_s36.sail_in1k | timm/poolformer_s36.sail_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8143 |  |  |
| timm_imagenet | convit_small.fb_in1k | timm/convit_small.fb_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8141 |  |  |
| timm_imagenet | resnetv2_50.a1h_in1k | timm/resnetv2_50.a1h_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8141 |  |  |
| timm_imagenet | tf_efficientnet_b1.ns_jft_in1k | timm/tf_efficientnet_b1.ns_jft_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8139 |  |  |
| timm_imagenet | swin_tiny_patch4_window7_224.ms_in1k | timm/swin_tiny_patch4_window7_224.ms_in1k | hf_id | image-classification | 0.029 | mit | 2023-03-18 | imagenet_top1=0.8139 |  |  |
| timm_imagenet | convmixer_1536_20.in1k | timm/convmixer_1536_20.in1k | hf_id | image-classification | 0.052 | mit | 2023-04-24 | imagenet_top1=0.8138 |  |  |
| timm_imagenet | deit3_small_patch16_224.fb_in1k | timm/deit3_small_patch16_224.fb_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.8138 |  |  |
| timm_imagenet | resnet50d.ra2_in1k | timm/resnet50d.ra2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8135 |  |  |
| timm_imagenet | gernet_l.idstcv_in1k | timm/gernet_l.idstcv_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8135 |  |  |
| timm_imagenet | fasternet_s.in1k | timm/fasternet_s.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2025-05-26 | imagenet_top1=0.8133 |  |  |
| timm_imagenet | repvit_m1_1.dist_450e_in1k | timm/repvit_m1_1.dist_450e_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8131 |  |  |
| timm_imagenet | efficientnet_el.ra_in1k | timm/efficientnet_el.ra_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8131 |  |  |
| timm_imagenet | resnext50_32x4d.a2_in1k | timm/resnext50_32x4d.a2_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.813 |  |  |
| timm_imagenet | seresnet50.ra2_in1k | timm/seresnet50.ra2_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8129 |  |  |
| timm_imagenet | mobilenetv4_hybrid_medium.e500_r224_in1k | timm/mobilenetv4_hybrid_medium.e500_r224_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2024-06-12 | imagenet_top1=0.8128 |  |  |
| timm_imagenet | senet154.gluon_in1k | timm/senet154.gluon_in1k | hf_id | image-classification | 0.115 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8126 |  |  |
| timm_imagenet | vit_small_patch16_rope_mixed_224.naver_in1k | timm/vit_small_patch16_rope_mixed_224.naver_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8125 |  |  |
| timm_imagenet | gcresnext50ts.ch_in1k | timm/gcresnext50ts.ch_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8124 |  |  |
| timm_imagenet | res2net101d.in1k | timm/res2net101d.in1k | hf_id | image-classification | 0.045 | unknown | 2023-04-24 | imagenet_top1=0.8124 |  |  |
| timm_imagenet | vit_small_patch16_rope_224.naver_in1k | timm/vit_small_patch16_rope_224.naver_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8122 |  |  |
| timm_imagenet | resnet50_gn.a1h_in1k | timm/resnet50_gn.a1h_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8122 |  |  |
| timm_imagenet | xcit_tiny_12_p8_224.fb_dist_in1k | timm/xcit_tiny_12_p8_224.fb_dist_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8121 |  |  |
| timm_imagenet | deit_small_distilled_patch16_224.fb_in1k | timm/deit_small_distilled_patch16_224.fb_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.812 |  |  |
| timm_imagenet | resnext50_32x4d.tv2_in1k | timm/resnext50_32x4d.tv2_in1k | hf_id | image-classification | 0.025 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8119 |  |  |
| timm_imagenet | lambda_resnet50ts.a1h_in1k | timm/lambda_resnet50ts.a1h_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8118 |  |  |
| timm_imagenet | resnet50d.a2_in1k | timm/resnet50d.a2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8116 |  |  |
| timm_imagenet | sebotnet33ts_256.a1h_in1k | timm/sebotnet33ts_256.a1h_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8116 |  |  |
| timm_imagenet | resmlp_36_224.fb_distilled_in1k | timm/resmlp_36_224.fb_distilled_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8115 |  |  |
| timm_imagenet | mobilevitv2_200.cvnets_in1k | timm/mobilevitv2_200.cvnets_in1k | hf_id | image-classification | 0.018 | other | 2023-04-24 | imagenet_top1=0.8115 |  |  |
| timm_imagenet | resnet50.fb_swsl_ig1b_ft_in1k | timm/resnet50.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.026 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8115 |  |  |
| timm_imagenet | resnest50d_4s2x40d.in1k | timm/resnest50d_4s2x40d.in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8115 |  |  |
| timm_imagenet | vit_small_patch16_384.augreg_in1k | timm/vit_small_patch16_384.augreg_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8113 |  |  |
| timm_imagenet | twins_pcpvt_small.in1k | timm/twins_pcpvt_small.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8112 |  |  |
| timm_imagenet | pit_s_224.in1k | timm/pit_s_224.in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8111 |  |  |
| timm_imagenet | seresnet50.a1_in1k | timm/seresnet50.a1_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8111 |  |  |
| timm_imagenet | vit_srelpos_small_patch16_224.sw_in1k | timm/vit_srelpos_small_patch16_224.sw_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2022-12-23 | imagenet_top1=0.8111 |  |  |
| timm_imagenet | vit_base_patch16_384.augreg_in1k | timm/vit_base_patch16_384.augreg_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.811 |  |  |
| timm_imagenet | seresnet50.a2_in1k | timm/seresnet50.a2_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8109 |  |  |
| timm_imagenet | fastvit_s12.apple_dist_in1k | timm/fastvit_s12.apple_dist_in1k | hf_id | image-classification | 0.01 | other | 2023-08-23 | imagenet_top1=0.8107 |  |  |
| timm_imagenet | mambaout_kobe.in1k | timm/mambaout_kobe.in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2024-10-11 | imagenet_top1=0.8106 |  |  |
| timm_imagenet | convnextv2_pico.fcmae_ft_in1k | timm/convnextv2_pico.fcmae_ft_in1k | hf_id | image-classification | 0.009 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.8106 |  |  |
| timm_imagenet | haloregnetz_b.ra3_in1k | timm/haloregnetz_b.ra3_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8106 |  |  |
| timm_imagenet | resnet152s.gluon_in1k | timm/resnet152s.gluon_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8105 |  |  |
| timm_imagenet | crossvit_small_240.in1k | timm/crossvit_small_240.in1k | hf_id | image-classification | 0.027 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8104 |  |  |
| timm_imagenet | resmlp_big_24_224.fb_in1k | timm/resmlp_big_24_224.fb_in1k | hf_id | image-classification | 0.129 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8103 |  |  |
| timm_imagenet | resnest50d_1s4x24d.in1k | timm/resnest50d_1s4x24d.in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8102 |  |  |
| timm_imagenet | vit_small_patch16_rope_ape_224.naver_in1k | timm/vit_small_patch16_rope_ape_224.naver_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8102 |  |  |
| timm_imagenet | resnet50.d_in1k | timm/resnet50.d_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8101 |  |  |
| timm_imagenet | sehalonet33ts.ra2_in1k | timm/sehalonet33ts.ra2_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2023-04-26 | imagenet_top1=0.8098 |  |  |
| timm_imagenet | vit_small_patch16_rope_mixed_ape_224.naver_in1k | timm/vit_small_patch16_rope_mixed_ape_224.naver_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2025-07-02 | imagenet_top1=0.8097 |  |  |
| timm_imagenet | swin_tiny_patch4_window7_224.ms_in22k_ft_in1k | timm/swin_tiny_patch4_window7_224.ms_in22k_ft_in1k | hf_id | image-classification | 0.029 | mit | 2023-03-18 | imagenet_top1=0.8097 |  |  |
| timm_imagenet | resnest50d.in1k | timm/resnest50d.in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-23 | imagenet_top1=0.8096 |  |  |
| timm_imagenet | cait_xxs24_384.fb_dist_in1k | timm/cait_xxs24_384.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8095 |  |  |
| timm_imagenet | xcit_tiny_12_p16_384.fb_dist_in1k | timm/xcit_tiny_12_p16_384.fb_dist_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8095 |  |  |
| timm_imagenet | resnext101_32x4d.fb_ssl_yfcc100m_ft_in1k | timm/resnext101_32x4d.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.044 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8094 |  |  |
| timm_imagenet | resnet50.c1_in1k | timm/resnet50.c1_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8093 |  |  |
| timm_imagenet | regnetx_032.tv2_in1k | timm/regnetx_032.tv2_in1k | hf_id | image-classification | 0.015 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8092 |  |  |
| timm_imagenet | swiftformer_l1.dist_in1k | timm/swiftformer_l1.dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2025-05-26 | imagenet_top1=0.8091 |  |  |
| timm_imagenet | cs3darknet_focus_l.c2ns_in1k | timm/cs3darknet_focus_l.c2ns_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8089 |  |  |
| timm_imagenet | seresnext101_32x4d.gluon_in1k | timm/seresnext101_32x4d.gluon_in1k | hf_id | image-classification | 0.049 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8089 |  |  |
| timm_imagenet | seresnext101_64x4d.gluon_in1k | timm/seresnext101_64x4d.gluon_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8088 |  |  |
| timm_imagenet | cs3darknet_l.c2ns_in1k | timm/cs3darknet_l.c2ns_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8088 |  |  |
| timm_imagenet | tf_efficientnet_b3.in1k | timm/tf_efficientnet_b3.in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-27 | imagenet_top1=0.8088 |  |  |
| timm_imagenet | tiny_vit_5m_224.dist_in22k_ft_in1k | timm/tiny_vit_5m_224.dist_in22k_ft_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-09-01 | imagenet_top1=0.8087 |  |  |
| timm_imagenet | mobilevitv2_175.cvnets_in1k | timm/mobilevitv2_175.cvnets_in1k | hf_id | image-classification | 0.014 | other | 2023-04-24 | imagenet_top1=0.8087 |  |  |
| timm_imagenet | efficientnet_b3_pruned.in1k | timm/efficientnet_b3_pruned.in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8086 |  |  |
| timm_imagenet | resnet50.c2_in1k | timm/resnet50.c2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8086 |  |  |
| timm_imagenet | resnet50.tv2_in1k | timm/resnet50.tv2_in1k | hf_id | image-classification | 0.026 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.8085 |  |  |
| timm_imagenet | fastvit_sa12.apple_in1k | timm/fastvit_sa12.apple_in1k | hf_id | image-classification | 0.012 | other | 2023-08-23 | imagenet_top1=0.8085 |  |  |
| timm_imagenet | repvit_m1_1.dist_300e_in1k | timm/repvit_m1_1.dist_300e_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8083 |  |  |
| timm_imagenet | tresnet_m.miil_in1k | timm/tresnet_m.miil_in1k | hf_id | image-classification | 0.031 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8082 |  |  |
| timm_imagenet | seresnet33ts.ra2_in1k | timm/seresnet33ts.ra2_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8081 |  |  |
| timm_imagenet | ecaresnet50d_pruned.miil_in1k | timm/ecaresnet50d_pruned.miil_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8081 |  |  |
| timm_imagenet | regnety_320.pycls_in1k | timm/regnety_320.pycls_in1k | hf_id | image-classification | 0.145 | mit | 2023-03-21 | imagenet_top1=0.808 |  |  |
| timm_imagenet | resnet50.a2_in1k | timm/resnet50.a2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8077 |  |  |
| timm_imagenet | resmlp_24_224.fb_distilled_in1k | timm/resmlp_24_224.fb_distilled_in1k | hf_id | image-classification | 0.03 | apache-2.0 | 2023-03-27 | imagenet_top1=0.8077 |  |  |
| timm_imagenet | poolformerv2_s24.sail_in1k | timm/poolformerv2_s24.sail_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8075 |  |  |
| timm_imagenet | regnetz_b16.ra3_in1k | timm/regnetz_b16.ra3_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8074 |  |  |
| timm_imagenet | vit_base_patch32_224.augreg_in21k_ft_in1k | timm/vit_base_patch32_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8073 |  |  |
| timm_imagenet | resnext50_32x4d.ra_in1k | timm/resnext50_32x4d.ra_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8072 |  |  |
| timm_imagenet | eca_resnet33ts.ra2_in1k | timm/eca_resnet33ts.ra2_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8072 |  |  |
| timm_imagenet | resnet50.b1k_in1k | timm/resnet50.b1k_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8071 |  |  |
| timm_imagenet | gernet_m.idstcv_in1k | timm/gernet_m.idstcv_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-03-22 | imagenet_top1=0.807 |  |  |
| timm_imagenet | mobilenet_edgetpu_v2_m.ra4_e3600_r224_in1k | timm/mobilenet_edgetpu_v2_m.ra4_e3600_r224_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2024-07-29 | imagenet_top1=0.8068 |  |  |
| timm_imagenet | resnext50d_32x4d.bt_in1k | timm/resnext50d_32x4d.bt_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8068 |  |  |
| timm_imagenet | regnety_016.tv2_in1k | timm/regnety_016.tv2_in1k | hf_id | image-classification | 0.011 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.8067 |  |  |
| timm_imagenet | nf_resnet50.ra2_in1k | timm/nf_resnet50.ra2_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-24 | imagenet_top1=0.8066 |  |  |
| timm_imagenet | resnet50.a1h_in1k | timm/resnet50.a1h_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8065 |  |  |
| timm_imagenet | hgnet_tiny.paddle_in1k | timm/hgnet_tiny.paddle_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2024-02-12 | imagenet_top1=0.8064 |  |  |
| timm_imagenet | resnext101_64x4d.gluon_in1k | timm/resnext101_64x4d.gluon_in1k | hf_id | image-classification | 0.084 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8064 |  |  |
| timm_imagenet | efficientnet_b2.ra_in1k | timm/efficientnet_b2.ra_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8061 |  |  |
| timm_imagenet | gcresnet33ts.ra2_in1k | timm/gcresnet33ts.ra2_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8059 |  |  |
| timm_imagenet | maxvit_rmlp_pico_rw_256.sw_in1k | timm/maxvit_rmlp_pico_rw_256.sw_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-01-20 | imagenet_top1=0.8055 |  |  |
| timm_imagenet | cspresnext50.ra_in1k | timm/cspresnext50.ra_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8055 |  |  |
| timm_imagenet | resnet152.a3_in1k | timm/resnet152.a3_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8055 |  |  |
| timm_imagenet | darknet53.c2ns_in1k | timm/darknet53.c2ns_in1k | hf_id | image-classification | 0.042 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8054 |  |  |
| timm_imagenet | darknetaa53.c2ns_in1k | timm/darknetaa53.c2ns_in1k | hf_id | image-classification | 0.036 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8053 |  |  |
| timm_imagenet | repvgg_b3.rvgg_in1k | timm/repvgg_b3.rvgg_in1k | hf_id | image-classification | 0.123 | mit | 2023-03-22 | imagenet_top1=0.8053 |  |  |
| timm_imagenet | efficientformer_l1.snap_dist_in1k | timm/efficientformer_l1.snap_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-02-03 | imagenet_top1=0.805 |  |  |
| timm_imagenet | mixnet_xl.ra_in1k | timm/mixnet_xl.ra_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8049 |  |  |
| timm_imagenet | vit_small_patch32_384.augreg_in21k_ft_in1k | timm/vit_small_patch32_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8048 |  |  |
| timm_imagenet | resnet152d.gluon_in1k | timm/resnet152d.gluon_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8048 |  |  |
| timm_imagenet | repvit_m2.dist_in1k | timm/repvit_m2.dist_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-08-25 | imagenet_top1=0.8047 |  |  |
| timm_imagenet | resnet50.b2k_in1k | timm/resnet50.b2k_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8047 |  |  |
| timm_imagenet | resnet101d.gluon_in1k | timm/resnet101d.gluon_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8047 |  |  |
| timm_imagenet | xcit_tiny_24_p16_224.fb_dist_in1k | timm/xcit_tiny_24_p16_224.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.8046 |  |  |
| timm_imagenet | convnext_pico_ols.d1_in1k | timm/convnext_pico_ols.d1_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8046 |  |  |
| timm_imagenet | edgenext_small_rw.sw_in1k | timm/edgenext_small_rw.sw_in1k | hf_id | image-classification | 0.008 | mit | 2023-04-23 | imagenet_top1=0.8045 |  |  |
| timm_imagenet | inception_resnet_v2.tf_in1k | timm/inception_resnet_v2.tf_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8043 |  |  |
| timm_imagenet | resnetv2_34d.ra4_e3600_r384_in1k | timm/resnetv2_34d.ra4_e3600_r384_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2024-11-17 | imagenet_top1=0.8043 |  |  |
| timm_imagenet | repvit_m1_0.dist_450e_in1k | timm/repvit_m1_0.dist_450e_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8043 |  |  |
| timm_imagenet | convnext_pico.d1_in1k | timm/convnext_pico.d1_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8043 |  |  |
| timm_imagenet | resnetv2_50x1_bit.goog_in21k_ft_in1k | timm/resnetv2_50x1_bit.goog_in21k_ft_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-03-22 | imagenet_top1=0.8039 |  |  |
| timm_imagenet | regnety_120.pycls_in1k | timm/regnety_120.pycls_in1k | hf_id | image-classification | 0.052 | mit | 2023-03-21 | imagenet_top1=0.8038 |  |  |
| timm_imagenet | mobilevitv2_150.cvnets_in1k | timm/mobilevitv2_150.cvnets_in1k | hf_id | image-classification | 0.011 | other | 2023-04-24 | imagenet_top1=0.8038 |  |  |
| timm_imagenet | ese_vovnet39b.ra_in1k | timm/ese_vovnet39b.ra_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8038 |  |  |
| timm_imagenet | fastvit_t12.apple_dist_in1k | timm/fastvit_t12.apple_dist_in1k | hf_id | image-classification | 0.008 | other | 2023-08-23 | imagenet_top1=0.8036 |  |  |
| timm_imagenet | resnext101_32x4d.gluon_in1k | timm/resnext101_32x4d.gluon_in1k | hf_id | image-classification | 0.044 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8034 |  |  |
| timm_imagenet | rexnet_150.nav_in1k | timm/rexnet_150.nav_in1k | hf_id | image-classification | 0.01 | mit | 2023-03-20 | imagenet_top1=0.8032 |  |  |
| timm_imagenet | efficientvit_b1.r288_in1k | timm/efficientvit_b1.r288_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-08-18 | imagenet_top1=0.8032 |  |  |
| timm_imagenet | resnext50_32x4d.fb_ssl_yfcc100m_ft_in1k | timm/resnext50_32x4d.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.025 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.8032 |  |  |
| timm_imagenet | tf_efficientnet_b2.ap_in1k | timm/tf_efficientnet_b2.ap_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-13 | imagenet_top1=0.803 |  |  |
| timm_imagenet | poolformer_s24.sail_in1k | timm/poolformer_s24.sail_in1k | hf_id | image-classification | 0.021 | apache-2.0 | 2023-05-05 | imagenet_top1=0.8029 |  |  |
| timm_imagenet | efficientnet_el_pruned.in1k | timm/efficientnet_el_pruned.in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2022-12-12 | imagenet_top1=0.8028 |  |  |
| timm_imagenet | regnety_160.pycls_in1k | timm/regnety_160.pycls_in1k | hf_id | image-classification | 0.084 | mit | 2023-03-21 | imagenet_top1=0.8028 |  |  |
| timm_imagenet | res2net50d.in1k | timm/res2net50d.in1k | hf_id | image-classification | 0.026 | unknown | 2023-04-24 | imagenet_top1=0.8028 |  |  |
| timm_imagenet | resnet101s.gluon_in1k | timm/resnet101s.gluon_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8028 |  |  |
| timm_imagenet | vit_wee_patch16_reg1_gap_256.sbb_in1k | timm/vit_wee_patch16_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2024-05-13 | imagenet_top1=0.8026 |  |  |
| timm_imagenet | regnetx_320.pycls_in1k | timm/regnetx_320.pycls_in1k | hf_id | image-classification | 0.108 | mit | 2023-03-21 | imagenet_top1=0.8026 |  |  |
| timm_imagenet | resnetblur50.bt_in1k | timm/resnetblur50.bt_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.8025 |  |  |
| timm_imagenet | tf_efficientnet_el.in1k | timm/tf_efficientnet_el.in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8025 |  |  |
| timm_imagenet | vit_base_patch16_224.sam_in1k | timm/vit_base_patch16_224.sam_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.8025 |  |  |
| timm_imagenet | tf_efficientnetv2_b2.in1k | timm/tf_efficientnetv2_b2.in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8023 |  |  |
| timm_imagenet | repvgg_b3g4.rvgg_in1k | timm/repvgg_b3g4.rvgg_in1k | hf_id | image-classification | 0.084 | mit | 2023-03-22 | imagenet_top1=0.8022 |  |  |
| timm_imagenet | skresnext50_32x4d.ra_in1k | timm/skresnext50_32x4d.ra_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-24 | imagenet_top1=0.8017 |  |  |
| timm_imagenet | dpn107.mx_in1k | timm/dpn107.mx_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8017 |  |  |
| timm_imagenet | convmixer_768_32.in1k | timm/convmixer_768_32.in1k | hf_id | image-classification | 0.021 | mit | 2023-04-24 | imagenet_top1=0.8016 |  |  |
| timm_imagenet | repvit_m1_0.dist_300e_in1k | timm/repvit_m1_0.dist_300e_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-10-20 | imagenet_top1=0.8015 |  |  |
| timm_imagenet | vit_pwee_patch16_reg1_gap_256.sbb_in1k | timm/vit_pwee_patch16_reg1_gap_256.sbb_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2024-05-10 | imagenet_top1=0.8008 |  |  |
| timm_imagenet | cspdarknet53.ra_in1k | timm/cspdarknet53.ra_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-12 | imagenet_top1=0.8008 |  |  |
| timm_imagenet | tf_efficientnet_b2.aa_in1k | timm/tf_efficientnet_b2.aa_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-13 | imagenet_top1=0.8007 |  |  |
| timm_imagenet | dpn92.mx_in1k | timm/dpn92.mx_in1k | hf_id | image-classification | 0.038 | apache-2.0 | 2023-04-21 | imagenet_top1=0.8003 |  |  |
| timm_imagenet | inception_resnet_v2.tf_ens_adv_in1k | timm/inception_resnet_v2.tf_ens_adv_in1k | hf_id | image-classification | 0.056 | apache-2.0 | 2023-04-25 | imagenet_top1=0.8 |  |  |
| timm_imagenet | resnet50.ram_in1k | timm/resnet50.ram_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7998 |  |  |
| timm_imagenet | resnetrs50.tf_in1k | timm/resnetrs50.tf_in1k | hf_id | image-classification | 0.036 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7993 |  |  |
| timm_imagenet | xception71.tf_in1k | timm/xception71.tf_in1k | hf_id | image-classification | 0.043 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7992 |  |  |
| timm_imagenet | hgnetv2_b1.ssld_stage2_ft_in1k | timm/hgnetv2_b1.ssld_stage2_ft_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-02-12 | imagenet_top1=0.7992 |  |  |
| timm_imagenet | seresnext50_32x4d.gluon_in1k | timm/seresnext50_32x4d.gluon_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7992 |  |  |
| timm_imagenet | mambaout_femto.in1k | timm/mambaout_femto.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2024-10-11 | imagenet_top1=0.7991 |  |  |
| timm_imagenet | resnet152c.gluon_in1k | timm/resnet152c.gluon_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.799 |  |  |
| timm_imagenet | efficientnet_b2_pruned.in1k | timm/efficientnet_b2_pruned.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-12 | imagenet_top1=0.799 |  |  |
| timm_imagenet | ecaresnet26t.ra2_in1k | timm/ecaresnet26t.ra2_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-04-05 | imagenet_top1=0.799 |  |  |
| timm_imagenet | fastvit_s12.apple_in1k | timm/fastvit_s12.apple_in1k | hf_id | image-classification | 0.01 | other | 2023-08-23 | imagenet_top1=0.7988 |  |  |
| timm_imagenet | regnety_080.pycls_in1k | timm/regnety_080.pycls_in1k | hf_id | image-classification | 0.039 | mit | 2023-03-21 | imagenet_top1=0.7987 |  |  |
| timm_imagenet | resnet50.ra_in1k | timm/resnet50.ra_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7986 |  |  |
| timm_imagenet | levit_conv_192.fb_dist_in1k | timm/levit_conv_192.fb_dist_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7986 |  |  |
| timm_imagenet | levit_192.fb_dist_in1k | timm/levit_192.fb_dist_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7986 |  |  |
| timm_imagenet | deit_small_patch16_224.fb_in1k | timm/deit_small_patch16_224.fb_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-03-28 | imagenet_top1=0.7986 |  |  |
| timm_imagenet | regnetx_160.pycls_in1k | timm/regnetx_160.pycls_in1k | hf_id | image-classification | 0.054 | mit | 2023-03-21 | imagenet_top1=0.7984 |  |  |
| timm_imagenet | mobilenetv4_conv_medium.e500_r224_in1k | timm/mobilenetv4_conv_medium.e500_r224_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2024-06-12 | imagenet_top1=0.7984 |  |  |
| timm_imagenet | dpn131.mx_in1k | timm/dpn131.mx_in1k | hf_id | image-classification | 0.079 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7984 |  |  |
| timm_imagenet | resnet101.a3_in1k | timm/resnet101.a3_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7984 |  |  |
| timm_imagenet | tf_efficientnet_lite3.in1k | timm/tf_efficientnet_lite3.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7981 |  |  |
| timm_imagenet | resmlp_36_224.fb_in1k | timm/resmlp_36_224.fb_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7977 |  |  |
| timm_imagenet | cait_xxs36_224.fb_dist_in1k | timm/cait_xxs36_224.fb_dist_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7975 |  |  |
| timm_imagenet | efficientvit_b1.r256_in1k | timm/efficientvit_b1.r256_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-08-18 | imagenet_top1=0.7973 |  |  |
| timm_imagenet | regnety_064.pycls_in1k | timm/regnety_064.pycls_in1k | hf_id | image-classification | 0.031 | mit | 2023-03-21 | imagenet_top1=0.7973 |  |  |
| timm_imagenet | resnet152.gluon_in1k | timm/resnet152.gluon_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7971 |  |  |
| timm_imagenet | xcit_tiny_12_p8_224.fb_in1k | timm/xcit_tiny_12_p8_224.fb_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7971 |  |  |
| timm_imagenet | resnet33ts.ra2_in1k | timm/resnet33ts.ra2_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7971 |  |  |
| timm_imagenet | efficientformerv2_s1.snap_dist_in1k | timm/efficientformerv2_s1.snap_dist_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7968 |  |  |
| timm_imagenet | fbnetv3_d.ra2_in1k | timm/fbnetv3_d.ra2_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7968 |  |  |
| timm_imagenet | mobilevitv2_125.cvnets_in1k | timm/mobilevitv2_125.cvnets_in1k | hf_id | image-classification | 0.007 | other | 2023-04-24 | imagenet_top1=0.7968 |  |  |
| timm_imagenet | dpn98.mx_in1k | timm/dpn98.mx_in1k | hf_id | image-classification | 0.062 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7966 |  |  |
| timm_imagenet | resnet50.bt_in1k | timm/resnet50.bt_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7965 |  |  |
| timm_imagenet | gmlp_s16_224.ra3_in1k | timm/gmlp_s16_224.ra3_in1k | hf_id | image-classification | 0.019 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7965 |  |  |
| timm_imagenet | resnetv2_34d.ra4_e3600_r224_in1k | timm/resnetv2_34d.ra4_e3600_r224_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7961 |  |  |
| timm_imagenet | tf_efficientnet_b2.in1k | timm/tf_efficientnet_b2.in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-04-27 | imagenet_top1=0.7961 |  |  |
| timm_imagenet | regnetx_120.pycls_in1k | timm/regnetx_120.pycls_in1k | hf_id | image-classification | 0.046 | mit | 2023-03-21 | imagenet_top1=0.7961 |  |  |
| timm_imagenet | cspresnet50.ra_in1k | timm/cspresnet50.ra_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-12 | imagenet_top1=0.7958 |  |  |
| timm_imagenet | xception65.tf_in1k | timm/xception65.tf_in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7956 |  |  |
| timm_imagenet | ecaresnet50t.a3_in1k | timm/ecaresnet50t.a3_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7955 |  |  |
| timm_imagenet | resnet101c.gluon_in1k | timm/resnet101c.gluon_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7954 |  |  |
| timm_imagenet | tf_efficientnetv2_b1.in1k | timm/tf_efficientnetv2_b1.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7952 |  |  |
| timm_imagenet | eca_halonext26ts.c1_in1k | timm/eca_halonext26ts.c1_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7952 |  |  |
| timm_imagenet | vit_relpos_base_patch32_plus_rpn_256.sw_in1k | timm/vit_relpos_base_patch32_plus_rpn_256.sw_in1k | hf_id | image-classification | 0.119 | apache-2.0 | 2022-12-23 | imagenet_top1=0.7951 |  |  |
| timm_imagenet | rexnet_130.nav_in1k | timm/rexnet_130.nav_in1k | hf_id | image-classification | 0.008 | mit | 2023-03-20 | imagenet_top1=0.7949 |  |  |
| timm_imagenet | xcit_tiny_24_p16_224.fb_in1k | timm/xcit_tiny_24_p16_224.fb_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7947 |  |  |
| timm_imagenet | hrnet_w64.ms_in1k | timm/hrnet_w64.ms_in1k | hf_id | image-classification | 0.128 | mit | 2023-04-24 | imagenet_top1=0.7946 |  |  |
| timm_imagenet | dla102x2.in1k | timm/dla102x2.in1k | hf_id | image-classification | 0.041 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7945 |  |  |
| timm_imagenet | mobileone_s4.apple_in1k | timm/mobileone_s4.apple_in1k | hf_id | image-classification | 0.015 | other | 2023-08-23 | imagenet_top1=0.7945 |  |  |
| timm_imagenet | regnetx_016.tv2_in1k | timm/regnetx_016.tv2_in1k | hf_id | image-classification | 0.009 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.7944 |  |  |
| timm_imagenet | repvgg_b2g4.rvgg_in1k | timm/repvgg_b2g4.rvgg_in1k | hf_id | image-classification | 0.062 | mit | 2023-03-22 | imagenet_top1=0.794 |  |  |
| timm_imagenet | resnet32ts.ra2_in1k | timm/resnet32ts.ra2_in1k | hf_id | image-classification | 0.018 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7939 |  |  |
| timm_imagenet | resmlp_24_224.fb_in1k | timm/resmlp_24_224.fb_in1k | hf_id | image-classification | 0.03 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7938 |  |  |
| timm_imagenet | nf_regnet_b1.ra2_in1k | timm/nf_regnet_b1.ra2_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-03-24 | imagenet_top1=0.7937 |  |  |
| timm_imagenet | efficientnet_b0.ra4_e3600_r224_in1k | timm/efficientnet_b0.ra4_e3600_r224_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2024-07-25 | imagenet_top1=0.7936 |  |  |
| timm_imagenet | shvit_s4.in1k | timm/shvit_s4.in1k | hf_id | image-classification | 0.017 | mit | 2025-05-26 | imagenet_top1=0.7936 |  |  |
| timm_imagenet | resnext50_32x4d.gluon_in1k | timm/resnext50_32x4d.gluon_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7935 |  |  |
| timm_imagenet | convnextv2_femto.fcmae_ft_in1k | timm/convnextv2_femto.fcmae_ft_in1k | hf_id | image-classification | 0.005 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.7934 |  |  |
| timm_imagenet | dpn68b.ra_in1k | timm/dpn68b.ra_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7934 |  |  |
| timm_imagenet | hrnet_w48.ms_in1k | timm/hrnet_w48.ms_in1k | hf_id | image-classification | 0.078 | mit | 2023-04-24 | imagenet_top1=0.7933 |  |  |
| timm_imagenet | tf_efficientnet_cc_b1_8e.in1k | timm/tf_efficientnet_cc_b1_8e.in1k | hf_id | image-classification | 0.04 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7932 |  |  |
| timm_imagenet | resnext101_32x8d.tv_in1k | timm/resnext101_32x8d.tv_in1k | hf_id | image-classification | 0.089 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7931 |  |  |
| timm_imagenet | resnet101.gluon_in1k | timm/resnet101.gluon_in1k | hf_id | image-classification | 0.045 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7931 |  |  |
| timm_imagenet | tf_efficientnet_b1.ap_in1k | timm/tf_efficientnet_b1.ap_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7929 |  |  |
| timm_imagenet | fastvit_t12.apple_in1k | timm/fastvit_t12.apple_in1k | hf_id | image-classification | 0.008 | other | 2023-08-23 | imagenet_top1=0.7928 |  |  |
| timm_imagenet | eca_botnext26ts_256.c1_in1k | timm/eca_botnext26ts_256.c1_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7926 |  |  |
| timm_imagenet | resnext50_32x4d.a3_in1k | timm/resnext50_32x4d.a3_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7926 |  |  |
| timm_imagenet | efficientnet_em.ra2_in1k | timm/efficientnet_em.ra2_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7926 |  |  |
| timm_imagenet | botnet26t_256.c1_in1k | timm/botnet26t_256.c1_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7926 |  |  |
| timm_imagenet | efficientvit_b1.r224_in1k | timm/efficientvit_b1.r224_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-08-18 | imagenet_top1=0.7925 |  |  |
| timm_imagenet | resnet50.fb_ssl_yfcc100m_ft_in1k | timm/resnet50.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.026 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.7925 |  |  |
| timm_imagenet | regnety_040.pycls_in1k | timm/regnety_040.pycls_in1k | hf_id | image-classification | 0.021 | mit | 2023-03-21 | imagenet_top1=0.7925 |  |  |
| timm_imagenet | regnetx_080.pycls_in1k | timm/regnetx_080.pycls_in1k | hf_id | image-classification | 0.04 | mit | 2023-03-21 | imagenet_top1=0.7921 |  |  |
| timm_imagenet | tiny_vit_5m_224.in1k | timm/tiny_vit_5m_224.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-09-01 | imagenet_top1=0.792 |  |  |
| timm_imagenet | res2net101_26w_4s.in1k | timm/res2net101_26w_4s.in1k | hf_id | image-classification | 0.045 | unknown | 2023-04-24 | imagenet_top1=0.7919 |  |  |
| timm_imagenet | pit_xs_distilled_224.in1k | timm/pit_xs_distilled_224.in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7917 |  |  |
| timm_imagenet | fbnetv3_b.ra2_in1k | timm/fbnetv3_b.ra2_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7915 |  |  |
| timm_imagenet | vit_base_patch16_224.augreg_in1k | timm/vit_base_patch16_224.augreg_in1k | hf_id | image-classification | 0.087 | apache-2.0 | 2022-12-22 | imagenet_top1=0.7915 |  |  |
| timm_imagenet | halonet26t.a1h_in1k | timm/halonet26t.a1h_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7913 |  |  |
| timm_imagenet | lambda_resnet26t.c1_in1k | timm/lambda_resnet26t.c1_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7913 |  |  |
| timm_imagenet | resnet50d.gluon_in1k | timm/resnet50d.gluon_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7908 |  |  |
| timm_imagenet | resnetv2_34.ra4_e3600_r224_in1k | timm/resnetv2_34.ra4_e3600_r224_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7907 |  |  |
| timm_imagenet | regnetx_064.pycls_in1k | timm/regnetx_064.pycls_in1k | hf_id | image-classification | 0.026 | mit | 2023-03-21 | imagenet_top1=0.7906 |  |  |
| timm_imagenet | repvit_m0_9.dist_450e_in1k | timm/repvit_m0_9.dist_450e_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-10-20 | imagenet_top1=0.7906 |  |  |
| timm_imagenet | hgnetv2_b1.ssld_stage1_in22k_in1k | timm/hgnetv2_b1.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-02-12 | imagenet_top1=0.7905 |  |  |
| timm_imagenet | resnet50.am_in1k | timm/resnet50.am_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.79 |  |  |
| timm_imagenet | resnet34.ra4_e3600_r224_in1k | timm/resnet34.ra4_e3600_r224_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7897 |  |  |
| timm_imagenet | mixnet_l.ft_in1k | timm/mixnet_l.ft_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7897 |  |  |
| timm_imagenet | lambda_resnet26rpt_256.c1_in1k | timm/lambda_resnet26rpt_256.c1_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7896 |  |  |
| timm_imagenet | res2net50_26w_8s.in1k | timm/res2net50_26w_8s.in1k | hf_id | image-classification | 0.048 | unknown | 2023-04-24 | imagenet_top1=0.7895 |  |  |
| timm_imagenet | hrnet_w40.ms_in1k | timm/hrnet_w40.ms_in1k | hf_id | image-classification | 0.058 | mit | 2023-04-24 | imagenet_top1=0.7893 |  |  |
| timm_imagenet | convnext_femto_ols.d1_in1k | timm/convnext_femto_ols.d1_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7892 |  |  |
| timm_imagenet | regnety_032.pycls_in1k | timm/regnety_032.pycls_in1k | hf_id | image-classification | 0.02 | mit | 2023-03-21 | imagenet_top1=0.789 |  |  |
| timm_imagenet | hrnet_w44.ms_in1k | timm/hrnet_w44.ms_in1k | hf_id | image-classification | 0.067 | mit | 2023-04-24 | imagenet_top1=0.7889 |  |  |
| timm_imagenet | wide_resnet101_2.tv_in1k | timm/wide_resnet101_2.tv_in1k | hf_id | image-classification | 0.127 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7886 |  |  |
| timm_imagenet | tf_efficientnet_b1.aa_in1k | timm/tf_efficientnet_b1.aa_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7884 |  |  |
| timm_imagenet | starnet_s4.in1k | timm/starnet_s4.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7882 |  |  |
| timm_imagenet | seresnext26d_32x4d.bt_in1k | timm/seresnext26d_32x4d.bt_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7882 |  |  |
| timm_imagenet | inception_v3.gluon_in1k | timm/inception_v3.gluon_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-25 | imagenet_top1=0.7881 |  |  |
| timm_imagenet | efficientnet_b1.ft_in1k | timm/efficientnet_b1.ft_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7881 |  |  |
| timm_imagenet | repghostnet_200.in1k | timm/repghostnet_200.in1k | hf_id | image-classification | 0.01 | mit | 2023-08-19 | imagenet_top1=0.788 |  |  |
| timm_imagenet | repvgg_b2.rvgg_in1k | timm/repvgg_b2.rvgg_in1k | hf_id | image-classification | 0.089 | mit | 2023-03-22 | imagenet_top1=0.7879 |  |  |
| timm_imagenet | tf_mixnet_l.in1k | timm/tf_mixnet_l.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7877 |  |  |
| timm_imagenet | vit_base_patch32_384.augreg_in1k | timm/vit_base_patch32_384.augreg_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-22 | imagenet_top1=0.7875 |  |  |
| timm_imagenet | resnet50d.a3_in1k | timm/resnet50d.a3_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7874 |  |  |
| timm_imagenet | fasternet_t2.in1k | timm/fasternet_t2.in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7874 |  |  |
| timm_imagenet | seresnext26t_32x4d.bt_in1k | timm/seresnext26t_32x4d.bt_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7874 |  |  |
| timm_imagenet | convnext_femto.d1_in1k | timm/convnext_femto.d1_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7871 |  |  |
| timm_imagenet | resnet50s.gluon_in1k | timm/resnet50s.gluon_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7871 |  |  |
| timm_imagenet | dla169.in1k | timm/dla169.in1k | hf_id | image-classification | 0.053 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.787 |  |  |
| timm_imagenet | pvt_v2_b1.in1k | timm/pvt_v2_b1.in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2023-04-25 | imagenet_top1=0.787 |  |  |
| timm_imagenet | regnety_008_tv.tv2_in1k | timm/regnety_008_tv.tv2_in1k | hf_id | image-classification | 0.006 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.7867 |  |  |
| timm_imagenet | repvit_m0_9.dist_300e_in1k | timm/repvit_m0_9.dist_300e_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-10-20 | imagenet_top1=0.7865 |  |  |
| timm_imagenet | hgnetv2_b0.ssld_stage2_ft_in1k | timm/hgnetv2_b0.ssld_stage2_ft_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-02-12 | imagenet_top1=0.7859 |  |  |
| timm_imagenet | res2net50_26w_6s.in1k | timm/res2net50_26w_6s.in1k | hf_id | image-classification | 0.037 | unknown | 2023-04-24 | imagenet_top1=0.7859 |  |  |
| timm_imagenet | xcit_tiny_12_p16_224.fb_dist_in1k | timm/xcit_tiny_12_p16_224.fb_dist_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7857 |  |  |
| timm_imagenet | tf_efficientnet_b1.in1k | timm/tf_efficientnet_b1.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-27 | imagenet_top1=0.7855 |  |  |
| timm_imagenet | repvit_m1.dist_in1k | timm/repvit_m1.dist_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-08-25 | imagenet_top1=0.7854 |  |  |
| timm_imagenet | dla102x.in1k | timm/dla102x.in1k | hf_id | image-classification | 0.026 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7852 |  |  |
| timm_imagenet | dla60_res2next.in1k | timm/dla60_res2next.in1k | hf_id | image-classification | 0.017 | unknown | 2023-04-24 | imagenet_top1=0.7849 |  |  |
| timm_imagenet | levit_conv_128.fb_dist_in1k | timm/levit_conv_128.fb_dist_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7849 |  |  |
| timm_imagenet | regnetx_040.pycls_in1k | timm/regnetx_040.pycls_in1k | hf_id | image-classification | 0.022 | mit | 2023-03-21 | imagenet_top1=0.7849 |  |  |
| timm_imagenet | wide_resnet50_2.tv_in1k | timm/wide_resnet50_2.tv_in1k | hf_id | image-classification | 0.069 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7849 |  |  |
| timm_imagenet | levit_128.fb_dist_in1k | timm/levit_128.fb_dist_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7849 |  |  |
| timm_imagenet | dla60_res2net.in1k | timm/dla60_res2net.in1k | hf_id | image-classification | 0.021 | unknown | 2023-04-24 | imagenet_top1=0.7848 |  |  |
| timm_imagenet | resnest26d.gluon_in1k | timm/resnest26d.gluon_in1k | hf_id | image-classification | 0.017 | apache-2.0 | 2023-04-23 | imagenet_top1=0.7848 |  |  |
| timm_imagenet | swiftformer_s.dist_in1k | timm/swiftformer_s.dist_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7846 |  |  |
| timm_imagenet | hrnet_w32.ms_in1k | timm/hrnet_w32.ms_in1k | hf_id | image-classification | 0.041 | mit | 2023-04-24 | imagenet_top1=0.7845 |  |  |
| timm_imagenet | resnet34d.ra2_in1k | timm/resnet34d.ra2_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7844 |  |  |
| timm_imagenet | vit_tiny_patch16_384.augreg_in21k_ft_in1k | timm/vit_tiny_patch16_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-22 | imagenet_top1=0.7844 |  |  |
| timm_imagenet | gcresnext26ts.ch_in1k | timm/gcresnext26ts.ch_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7844 |  |  |
| timm_imagenet | selecsls60b.in1k | timm/selecsls60b.in1k | hf_id | image-classification | 0.033 | cc-by-4.0 | 2023-04-25 | imagenet_top1=0.7841 |  |  |
| timm_imagenet | cait_xxs24_224.fb_dist_in1k | timm/cait_xxs24_224.fb_dist_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-13 | imagenet_top1=0.784 |  |  |
| timm_imagenet | tf_efficientnetv2_b0.in1k | timm/tf_efficientnetv2_b0.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7839 |  |  |
| timm_imagenet | repvgg_b1.rvgg_in1k | timm/repvgg_b1.rvgg_in1k | hf_id | image-classification | 0.057 | mit | 2023-03-22 | imagenet_top1=0.7837 |  |  |
| timm_imagenet | resnet26t.ra2_in1k | timm/resnet26t.ra2_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7833 |  |  |
| timm_imagenet | resnet152.tv_in1k | timm/resnet152.tv_in1k | hf_id | image-classification | 0.06 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7833 |  |  |
| timm_imagenet | seresnext26ts.ch_in1k | timm/seresnext26ts.ch_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7829 |  |  |
| timm_imagenet | bat_resnext26ts.ch_in1k | timm/bat_resnext26ts.ch_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7828 |  |  |
| timm_imagenet | efficientnet_b1_pruned.in1k | timm/efficientnet_b1_pruned.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7825 |  |  |
| timm_imagenet | res2next50.in1k | timm/res2next50.in1k | hf_id | image-classification | 0.025 | unknown | 2023-04-24 | imagenet_top1=0.7824 |  |  |
| timm_imagenet | dla60x.in1k | timm/dla60x.in1k | hf_id | image-classification | 0.017 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7823 |  |  |
| timm_imagenet | hrnet_w30.ms_in1k | timm/hrnet_w30.ms_in1k | hf_id | image-classification | 0.038 | mit | 2023-04-24 | imagenet_top1=0.782 |  |  |
| timm_imagenet | hrnet_w18_small_v2.gluon_in1k | timm/hrnet_w18_small_v2.gluon_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-08-03 | imagenet_top1=0.782 |  |  |
| timm_imagenet | pit_xs_224.in1k | timm/pit_xs_224.in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-26 | imagenet_top1=0.782 |  |  |
| timm_imagenet | visformer_tiny.in1k | timm/visformer_tiny.in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7816 |  |  |
| timm_imagenet | regnetx_032.pycls_in1k | timm/regnetx_032.pycls_in1k | hf_id | image-classification | 0.015 | mit | 2023-03-21 | imagenet_top1=0.7816 |  |  |
| timm_imagenet | res2net50_14w_8s.in1k | timm/res2net50_14w_8s.in1k | hf_id | image-classification | 0.025 | unknown | 2023-04-24 | imagenet_top1=0.7814 |  |  |
| timm_imagenet | tf_efficientnet_em.in1k | timm/tf_efficientnet_em.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7813 |  |  |
| timm_imagenet | efficientnet_es.ra_in1k | timm/efficientnet_es.ra_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-12 | imagenet_top1=0.781 |  |  |
| timm_imagenet | hardcorenas_f.miil_green_in1k | timm/hardcorenas_f.miil_green_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.781 |  |  |
| timm_imagenet | mobilevitv2_100.cvnets_in1k | timm/mobilevitv2_100.cvnets_in1k | hf_id | image-classification | 0.005 | other | 2023-04-24 | imagenet_top1=0.7809 |  |  |
| timm_imagenet | resnet50.a3_in1k | timm/resnet50.a3_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7805 |  |  |
| timm_imagenet | gmixer_24_224.ra3_in1k | timm/gmixer_24_224.ra3_in1k | hf_id | image-classification | 0.025 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7805 |  |  |
| timm_imagenet | hgnetv2_b0.ssld_stage1_in22k_in1k | timm/hgnetv2_b0.ssld_stage1_in22k_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-02-12 | imagenet_top1=0.7804 |  |  |
| timm_imagenet | eca_resnext26ts.ch_in1k | timm/eca_resnext26ts.ch_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7802 |  |  |
| timm_imagenet | resnet50c.gluon_in1k | timm/resnet50c.gluon_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7802 |  |  |
| timm_imagenet | dla102.in1k | timm/dla102.in1k | hf_id | image-classification | 0.033 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7802 |  |  |
| timm_imagenet | poolformerv2_s12.sail_in1k | timm/poolformerv2_s12.sail_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-05-05 | imagenet_top1=0.7801 |  |  |
| timm_imagenet | mobileone_s3.apple_in1k | timm/mobileone_s3.apple_in1k | hf_id | image-classification | 0.01 | other | 2023-08-23 | imagenet_top1=0.78 |  |  |
| timm_imagenet | res2net50_26w_4s.in1k | timm/res2net50_26w_4s.in1k | hf_id | image-classification | 0.026 | unknown | 2023-04-24 | imagenet_top1=0.7799 |  |  |
| timm_imagenet | selecsls60.in1k | timm/selecsls60.in1k | hf_id | image-classification | 0.031 | cc-by-4.0 | 2023-04-25 | imagenet_top1=0.7797 |  |  |
| timm_imagenet | tf_efficientnet_cc_b0_8e.in1k | timm/tf_efficientnet_cc_b0_8e.in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7796 |  |  |
| timm_imagenet | resmlp_12_224.fb_distilled_in1k | timm/resmlp_12_224.fb_distilled_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7795 |  |  |
| timm_imagenet | resnet34.a1_in1k | timm/resnet34.a1_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7793 |  |  |
| timm_imagenet | regnety_016.pycls_in1k | timm/regnety_016.pycls_in1k | hf_id | image-classification | 0.011 | mit | 2023-03-21 | imagenet_top1=0.7788 |  |  |
| timm_imagenet | inception_v3.tf_in1k | timm/inception_v3.tf_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-25 | imagenet_top1=0.7787 |  |  |
| timm_imagenet | rexnet_100.nav_in1k | timm/rexnet_100.nav_in1k | hf_id | image-classification | 0.005 | mit | 2023-03-20 | imagenet_top1=0.7786 |  |  |
| timm_imagenet | ghostnetv2_160.in1k | timm/ghostnetv2_160.in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-08-20 | imagenet_top1=0.7784 |  |  |
| timm_imagenet | xcit_nano_12_p8_384.fb_dist_in1k | timm/xcit_nano_12_p8_384.fb_dist_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7781 |  |  |
| timm_imagenet | convnextv2_atto.fcmae_ft_in1k | timm/convnextv2_atto.fcmae_ft_in1k | hf_id | image-classification | 0.004 | cc-by-nc-4.0 | 2023-01-05 | imagenet_top1=0.7779 |  |  |
| timm_imagenet | ese_vovnet19b_dw.ra_in1k | timm/ese_vovnet19b_dw.ra_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7779 |  |  |
| timm_imagenet | hardcorenas_e.miil_green_in1k | timm/hardcorenas_e.miil_green_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7779 |  |  |
| timm_imagenet | tinynet_a.in1k | timm/tinynet_a.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7767 |  |  |
| timm_imagenet | cs3darknet_m.c2ns_in1k | timm/cs3darknet_m.c2ns_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-04-12 | imagenet_top1=0.7764 |  |  |
| timm_imagenet | resnext50_32x4d.tv_in1k | timm/resnext50_32x4d.tv_in1k | hf_id | image-classification | 0.025 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7763 |  |  |
| timm_imagenet | mobilenetv1_125.ra4_e3600_r224_in1k | timm/mobilenetv1_125.ra4_e3600_r224_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-08-14 | imagenet_top1=0.7761 |  |  |
| timm_imagenet | repvgg_b1g4.rvgg_in1k | timm/repvgg_b1g4.rvgg_in1k | hf_id | image-classification | 0.04 | mit | 2023-03-22 | imagenet_top1=0.7761 |  |  |
| timm_imagenet | inception_v3.tf_adv_in1k | timm/inception_v3.tf_adv_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-25 | imagenet_top1=0.776 |  |  |
| timm_imagenet | resnet50.gluon_in1k | timm/resnet50.gluon_in1k | hf_id | image-classification | 0.026 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7758 |  |  |
| timm_imagenet | res2net50_48w_2s.in1k | timm/res2net50_48w_2s.in1k | hf_id | image-classification | 0.025 | unknown | 2023-04-24 | imagenet_top1=0.7753 |  |  |
| timm_imagenet | mobileone_s2.apple_in1k | timm/mobileone_s2.apple_in1k | hf_id | image-classification | 0.008 | other | 2023-08-23 | imagenet_top1=0.775 |  |  |
| timm_imagenet | dpn68b.mx_in1k | timm/dpn68b.mx_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7749 |  |  |
| timm_imagenet | repghostnet_150.in1k | timm/repghostnet_150.in1k | hf_id | image-classification | 0.007 | mit | 2023-08-19 | imagenet_top1=0.7747 |  |  |
| timm_imagenet | inception_v3.tv_in1k | timm/inception_v3.tv_in1k | hf_id | image-classification | 0.024 | apache-2.0 | 2023-04-25 | imagenet_top1=0.7747 |  |  |
| timm_imagenet | tf_efficientnet_lite2.in1k | timm/tf_efficientnet_lite2.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7747 |  |  |
| timm_imagenet | hardcorenas_d.miil_green_in1k | timm/hardcorenas_d.miil_green_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7745 |  |  |
| timm_imagenet | resnet26d.bt_in1k | timm/resnet26d.bt_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7742 |  |  |
| timm_imagenet | resnet101.tv_in1k | timm/resnet101.tv_in1k | hf_id | image-classification | 0.045 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.774 |  |  |
| timm_imagenet | densenet161.tv_in1k | timm/densenet161.tv_in1k | hf_id | image-classification | 0.029 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7738 |  |  |
| timm_imagenet | starnet_s3.in1k | timm/starnet_s3.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7738 |  |  |
| timm_imagenet | shvit_s3.in1k | timm/shvit_s3.in1k | hf_id | image-classification | 0.014 | mit | 2025-05-26 | imagenet_top1=0.7736 |  |  |
| timm_imagenet | tf_efficientnet_cc_b0_4e.in1k | timm/tf_efficientnet_cc_b0_4e.in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7732 |  |  |
| timm_imagenet | densenetblur121d.ra_in1k | timm/densenetblur121d.ra_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7732 |  |  |
| timm_imagenet | mobilenetv2_120d.ra_in1k | timm/mobilenetv2_120d.ra_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-13 | imagenet_top1=0.773 |  |  |
| timm_imagenet | regnetx_008.tv2_in1k | timm/regnetx_008.tv2_in1k | hf_id | image-classification | 0.007 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.7729 |  |  |
| timm_imagenet | cs3darknet_focus_m.c2ns_in1k | timm/cs3darknet_focus_m.c2ns_in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-04-12 | imagenet_top1=0.7729 |  |  |
| timm_imagenet | densenet201.tv_in1k | timm/densenet201.tv_in1k | hf_id | image-classification | 0.02 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7728 |  |  |
| timm_imagenet | mixnet_m.ft_in1k | timm/mixnet_m.ft_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7727 |  |  |
| timm_imagenet | poolformer_s12.sail_in1k | timm/poolformer_s12.sail_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-05-05 | imagenet_top1=0.7724 |  |  |
| timm_imagenet | convnext_atto_ols.a2_in1k | timm/convnext_atto_ols.a2_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7722 |  |  |
| timm_imagenet | resnext26ts.ra2_in1k | timm/resnext26ts.ra2_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7719 |  |  |
| timm_imagenet | selecsls42b.in1k | timm/selecsls42b.in1k | hf_id | image-classification | 0.032 | cc-by-4.0 | 2023-04-25 | imagenet_top1=0.7718 |  |  |
| timm_imagenet | mobilenetv3_large_100.ra4_e3600_r224_in1k | timm/mobilenetv3_large_100.ra4_e3600_r224_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2024-09-02 | imagenet_top1=0.7718 |  |  |
| timm_imagenet | fastvit_t8.apple_dist_in1k | timm/fastvit_t8.apple_dist_in1k | hf_id | image-classification | 0.004 | other | 2023-08-23 | imagenet_top1=0.7717 |  |  |
| timm_imagenet | resnet34.a2_in1k | timm/resnet34.a2_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7715 |  |  |
| timm_imagenet | xcit_tiny_12_p16_224.fb_in1k | timm/xcit_tiny_12_p16_224.fb_in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7712 |  |  |
| timm_imagenet | tf_efficientnet_b0.ap_in1k | timm/tf_efficientnet_b0.ap_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.771 |  |  |
| timm_imagenet | hardcorenas_c.miil_green_in1k | timm/hardcorenas_c.miil_green_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7709 |  |  |
| timm_imagenet | efficientvit_m5.r224_in1k | timm/efficientvit_m5.r224_in1k | hf_id | image-classification | 0.013 | mit | 2023-08-18 | imagenet_top1=0.7709 |  |  |
| timm_imagenet | dla60.in1k | timm/dla60.in1k | hf_id | image-classification | 0.022 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7704 |  |  |
| timm_imagenet | seresnet50.a3_in1k | timm/seresnet50.a3_in1k | hf_id | image-classification | 0.028 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7704 |  |  |
| timm_imagenet | convnext_atto.d2_in1k | timm/convnext_atto.d2_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7702 |  |  |
| timm_imagenet | crossvit_9_dagger_240.in1k | timm/crossvit_9_dagger_240.in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7699 |  |  |
| timm_imagenet | skresnet34.ra_in1k | timm/skresnet34.ra_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7696 |  |  |
| timm_imagenet | tf_mixnet_m.in1k | timm/tf_mixnet_m.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7695 |  |  |
| timm_imagenet | convmixer_1024_20_ks9_p14.in1k | timm/convmixer_1024_20_ks9_p14.in1k | hf_id | image-classification | 0.024 | mit | 2023-04-24 | imagenet_top1=0.7694 |  |  |
| timm_imagenet | regnetx_016.pycls_in1k | timm/regnetx_016.pycls_in1k | hf_id | image-classification | 0.009 | mit | 2023-03-21 | imagenet_top1=0.7694 |  |  |
| timm_imagenet | ghostnetv3_100.in1k | timm/ghostnetv3_100.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7694 |  |  |
| timm_imagenet | tf_efficientnet_b0.aa_in1k | timm/tf_efficientnet_b0.aa_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7688 |  |  |
| timm_imagenet | gernet_s.idstcv_in1k | timm/gernet_s.idstcv_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-03-22 | imagenet_top1=0.7687 |  |  |
| timm_imagenet | hrnet_w18.ms_in1k | timm/hrnet_w18.ms_in1k | hf_id | image-classification | 0.021 | mit | 2023-04-24 | imagenet_top1=0.7677 |  |  |
| timm_imagenet | ghostnetv2_130.in1k | timm/ghostnetv2_130.in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-08-20 | imagenet_top1=0.7675 |  |  |
| timm_imagenet | tf_efficientnet_lite1.in1k | timm/tf_efficientnet_lite1.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7667 |  |  |
| timm_imagenet | resmlp_12_224.fb_in1k | timm/resmlp_12_224.fb_in1k | hf_id | image-classification | 0.015 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7666 |  |  |
| timm_imagenet | mixer_b16_224.goog_in21k_ft_in1k | timm/mixer_b16_224.goog_in21k_ft_in1k | hf_id | image-classification | 0.06 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7662 |  |  |
| timm_imagenet | tf_efficientnet_es.in1k | timm/tf_efficientnet_es.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7661 |  |  |
| timm_imagenet | mobilenetv1_100h.ra4_e3600_r224_in1k | timm/mobilenetv1_100h.ra4_e3600_r224_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2024-07-25 | imagenet_top1=0.766 |  |  |
| timm_imagenet | hardcorenas_b.miil_green_in1k | timm/hardcorenas_b.miil_green_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7655 |  |  |
| timm_imagenet | tf_efficientnet_b0.in1k | timm/tf_efficientnet_b0.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-27 | imagenet_top1=0.7654 |  |  |
| timm_imagenet | levit_conv_128s.fb_dist_in1k | timm/levit_conv_128s.fb_dist_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7653 |  |  |
| timm_imagenet | mobilenetv2_140.ra_in1k | timm/mobilenetv2_140.ra_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7653 |  |  |
| timm_imagenet | levit_128s.fb_dist_in1k | timm/levit_128s.fb_dist_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-02-03 | imagenet_top1=0.7652 |  |  |
| timm_imagenet | resnet34.bt_in1k | timm/resnet34.bt_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7651 |  |  |
| timm_imagenet | repvgg_a2.rvgg_in1k | timm/repvgg_a2.rvgg_in1k | hf_id | image-classification | 0.028 | mit | 2023-03-22 | imagenet_top1=0.7649 |  |  |
| timm_imagenet | densenet121.ra_in1k | timm/densenet121.ra_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7649 |  |  |
| timm_imagenet | resnet26.bt_in1k | timm/resnet26.bt_in1k | hf_id | image-classification | 0.016 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7638 |  |  |
| timm_imagenet | repghostnet_130.in1k | timm/repghostnet_130.in1k | hf_id | image-classification | 0.006 | mit | 2023-08-19 | imagenet_top1=0.7638 |  |  |
| timm_imagenet | regnety_008.pycls_in1k | timm/regnety_008.pycls_in1k | hf_id | image-classification | 0.006 | mit | 2023-03-21 | imagenet_top1=0.7633 |  |  |
| timm_imagenet | xcit_nano_12_p8_224.fb_dist_in1k | timm/xcit_nano_12_p8_224.fb_dist_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7633 |  |  |
| timm_imagenet | dpn68.mx_in1k | timm/dpn68.mx_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-04-21 | imagenet_top1=0.763 |  |  |
| timm_imagenet | fastvit_t8.apple_in1k | timm/fastvit_t8.apple_in1k | hf_id | image-classification | 0.004 | other | 2023-08-23 | imagenet_top1=0.7618 |  |  |
| timm_imagenet | resnet50.tv_in1k | timm/resnet50.tv_in1k | hf_id | image-classification | 0.026 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.7616 |  |  |
| timm_imagenet | efficientformerv2_s0.snap_dist_in1k | timm/efficientformerv2_s0.snap_dist_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2023-02-03 | imagenet_top1=0.761 |  |  |
| timm_imagenet | mobilenetv1_100.ra4_e3600_r224_in1k | timm/mobilenetv1_100.ra4_e3600_r224_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2024-07-25 | imagenet_top1=0.7609 |  |  |
| timm_imagenet | resnetv2_18d.ra4_e3600_r224_in1k | timm/resnetv2_18d.ra4_e3600_r224_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7606 |  |  |
| timm_imagenet | resnet18d.ra4_e3600_r224_in1k | timm/resnet18d.ra4_e3600_r224_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7601 |  |  |
| timm_imagenet | vit_small_patch32_224.augreg_in21k_ft_in1k | timm/vit_small_patch32_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.023 | apache-2.0 | 2022-12-22 | imagenet_top1=0.7601 |  |  |
| timm_imagenet | mixnet_s.ft_in1k | timm/mixnet_s.ft_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-12 | imagenet_top1=0.76 |  |  |
| timm_imagenet | vit_tiny_r_s16_p8_384.augreg_in21k_ft_in1k | timm/vit_tiny_r_s16_p8_384.augreg_in21k_ft_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-23 | imagenet_top1=0.7596 |  |  |
| timm_imagenet | hardcorenas_a.miil_green_in1k | timm/hardcorenas_a.miil_green_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7593 |  |  |
| timm_imagenet | densenet169.tv_in1k | timm/densenet169.tv_in1k | hf_id | image-classification | 0.014 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7592 |  |  |
| timm_imagenet | fasternet_t1.in1k | timm/fasternet_t1.in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7592 |  |  |
| timm_imagenet | mobileone_s1.apple_in1k | timm/mobileone_s1.apple_in1k | hf_id | image-classification | 0.005 | other | 2023-08-23 | imagenet_top1=0.7576 |  |  |
| timm_imagenet | edgenext_x_small.in1k | timm/edgenext_x_small.in1k | hf_id | image-classification | 0.002 | mit | 2023-04-23 | imagenet_top1=0.7571 |  |  |
| timm_imagenet | tf_mixnet_s.in1k | timm/tf_mixnet_s.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7566 |  |  |
| timm_imagenet | mobilenetv4_conv_small.e3600_r256_in1k | timm/mobilenetv4_conv_small.e3600_r256_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2024-12-03 | imagenet_top1=0.7562 |  |  |
| timm_imagenet | mobilenetv3_rw.rmsp_in1k | timm/mobilenetv3_rw.rmsp_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7562 |  |  |
| timm_imagenet | mobilevitv2_075.cvnets_in1k | timm/mobilevitv2_075.cvnets_in1k | hf_id | image-classification | 0.003 | other | 2023-04-24 | imagenet_top1=0.7561 |  |  |
| timm_imagenet | swiftformer_xs.dist_in1k | timm/swiftformer_xs.dist_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2025-05-26 | imagenet_top1=0.756 |  |  |
| timm_imagenet | regnety_004.tv2_in1k | timm/regnety_004.tv2_in1k | hf_id | image-classification | 0.004 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.7559 |  |  |
| timm_imagenet | resnest14d.gluon_in1k | timm/resnest14d.gluon_in1k | hf_id | image-classification | 0.011 | apache-2.0 | 2023-04-23 | imagenet_top1=0.7552 |  |  |
| timm_imagenet | tf_mobilenetv3_large_100.in1k | timm/tf_mobilenetv3_large_100.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7551 |  |  |
| timm_imagenet | efficientnet_lite0.ra_in1k | timm/efficientnet_lite0.ra_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7549 |  |  |
| timm_imagenet | xcit_nano_12_p16_384.fb_dist_in1k | timm/xcit_nano_12_p16_384.fb_dist_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7546 |  |  |
| timm_imagenet | semnasnet_100.rmsp_in1k | timm/semnasnet_100.rmsp_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7545 |  |  |
| timm_imagenet | resnetv2_18.ra4_e3600_r224_in1k | timm/resnetv2_18.ra4_e3600_r224_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2024-10-31 | imagenet_top1=0.7536 |  |  |
| timm_imagenet | inception_next_atto.sail_in1k | timm/inception_next_atto.sail_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2024-12-06 | imagenet_top1=0.7535 |  |  |
| timm_imagenet | regnety_006.pycls_in1k | timm/regnety_006.pycls_in1k | hf_id | image-classification | 0.006 | mit | 2023-03-21 | imagenet_top1=0.7527 |  |  |
| timm_imagenet | ghostnetv2_100.in1k | timm/ghostnetv2_100.in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-08-20 | imagenet_top1=0.7519 |  |  |
| timm_imagenet | shvit_s2.in1k | timm/shvit_s2.in1k | hf_id | image-classification | 0.012 | mit | 2025-05-26 | imagenet_top1=0.7518 |  |  |
| timm_imagenet | repvgg_b0.rvgg_in1k | timm/repvgg_b0.rvgg_in1k | hf_id | image-classification | 0.016 | mit | 2023-03-22 | imagenet_top1=0.7516 |  |  |
| timm_imagenet | fbnetc_100.rmsp_in1k | timm/fbnetc_100.rmsp_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7512 |  |  |
| timm_imagenet | hrnet_w18_small_v2.ms_in1k | timm/hrnet_w18_small_v2.ms_in1k | hf_id | image-classification | 0.016 | mit | 2023-04-24 | imagenet_top1=0.7509 |  |  |
| timm_imagenet | repghostnet_111.in1k | timm/repghostnet_111.in1k | hf_id | image-classification | 0.005 | mit | 2023-08-19 | imagenet_top1=0.7506 |  |  |
| timm_imagenet | mobilenetv2_110d.ra_in1k | timm/mobilenetv2_110d.ra_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7506 |  |  |
| timm_imagenet | regnetx_008.pycls_in1k | timm/regnetx_008.pycls_in1k | hf_id | image-classification | 0.007 | mit | 2023-03-21 | imagenet_top1=0.7505 |  |  |
| timm_imagenet | efficientnet_es_pruned.in1k | timm/efficientnet_es_pruned.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-12 | imagenet_top1=0.7501 |  |  |
| timm_imagenet | tinynet_b.in1k | timm/tinynet_b.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7495 |  |  |
| timm_imagenet | vit_base_patch32_224.augreg_in1k | timm/vit_base_patch32_224.augreg_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-22 | imagenet_top1=0.7491 |  |  |
| timm_imagenet | tf_efficientnet_lite0.in1k | timm/tf_efficientnet_lite0.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7485 |  |  |
| timm_imagenet | densenet121.tv_in1k | timm/densenet121.tv_in1k | hf_id | image-classification | 0.008 | apache-2.0 | 2023-04-21 | imagenet_top1=0.7475 |  |  |
| timm_imagenet | mnasnet_100.rmsp_in1k | timm/mnasnet_100.rmsp_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7467 |  |  |
| timm_imagenet | starnet_s2.in1k | timm/starnet_s2.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7467 |  |  |
| timm_imagenet | dla34.in1k | timm/dla34.in1k | hf_id | image-classification | 0.016 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.7463 |  |  |
| timm_imagenet | mobilevit_xs.cvnets_in1k | timm/mobilevit_xs.cvnets_in1k | hf_id | image-classification | 0.002 | other | 2023-04-24 | imagenet_top1=0.7462 |  |  |
| timm_imagenet | regnetx_004_tv.tv2_in1k | timm/regnetx_004_tv.tv2_in1k | hf_id | image-classification | 0.006 | bsd-3-clause | 2023-03-21 | imagenet_top1=0.746 |  |  |
| timm_imagenet | resnet34.gluon_in1k | timm/resnet34.gluon_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7457 |  |  |
| timm_imagenet | deit_tiny_distilled_patch16_224.fb_in1k | timm/deit_tiny_distilled_patch16_224.fb_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-03-28 | imagenet_top1=0.7454 |  |  |
| timm_imagenet | repvgg_a1.rvgg_in1k | timm/repvgg_a1.rvgg_in1k | hf_id | image-classification | 0.014 | mit | 2023-08-23 | imagenet_top1=0.7447 |  |  |
| timm_imagenet | efficientvit_m4.r224_in1k | timm/efficientvit_m4.r224_in1k | hf_id | image-classification | 0.009 | mit | 2023-08-18 | imagenet_top1=0.7434 |  |  |
| timm_imagenet | mobilenetv4_conv_small.e1200_r224_in1k | timm/mobilenetv4_conv_small.e1200_r224_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2024-06-12 | imagenet_top1=0.7428 |  |  |
| timm_imagenet | pit_ti_distilled_224.in1k | timm/pit_ti_distilled_224.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7428 |  |  |
| timm_imagenet | vgg19_bn.tv_in1k | timm/vgg19_bn.tv_in1k | hf_id | image-classification | 0.144 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.7423 |  |  |
| timm_imagenet | repghostnet_100.in1k | timm/repghostnet_100.in1k | hf_id | image-classification | 0.004 | mit | 2023-08-19 | imagenet_top1=0.7421 |  |  |
| timm_imagenet | spnasnet_100.rmsp_in1k | timm/spnasnet_100.rmsp_in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7409 |  |  |
| timm_imagenet | regnety_004.pycls_in1k | timm/regnety_004.pycls_in1k | hf_id | image-classification | 0.004 | mit | 2023-03-21 | imagenet_top1=0.74 |  |  |
| timm_imagenet | crossvit_9_240.in1k | timm/crossvit_9_240.in1k | hf_id | image-classification | 0.009 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7399 |  |  |
| timm_imagenet | ghostnet_100.in1k | timm/ghostnet_100.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-08-19 | imagenet_top1=0.7396 |  |  |
| timm_imagenet | hrnet_w18_small.gluon_in1k | timm/hrnet_w18_small.gluon_in1k | hf_id | image-classification | 0.013 | apache-2.0 | 2023-08-03 | imagenet_top1=0.7393 |  |  |
| timm_imagenet | regnetx_006.pycls_in1k | timm/regnetx_006.pycls_in1k | hf_id | image-classification | 0.006 | mit | 2023-03-21 | imagenet_top1=0.739 |  |  |
| timm_imagenet | xcit_nano_12_p8_224.fb_in1k | timm/xcit_nano_12_p8_224.fb_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.739 |  |  |
| timm_imagenet | resnet18d.ra2_in1k | timm/resnet18d.ra2_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7379 |  |  |
| timm_imagenet | vit_base_patch32_224.sam_in1k | timm/vit_base_patch32_224.sam_in1k | hf_id | image-classification | 0.088 | apache-2.0 | 2022-12-22 | imagenet_top1=0.737 |  |  |
| timm_imagenet | starnet_s1.in1k | timm/starnet_s1.in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7353 |  |  |
| timm_imagenet | tf_mobilenetv3_large_075.in1k | timm/tf_mobilenetv3_large_075.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7344 |  |  |
| timm_imagenet | efficientvit_m3.r224_in1k | timm/efficientvit_m3.r224_in1k | hf_id | image-classification | 0.007 | mit | 2023-08-18 | imagenet_top1=0.7339 |  |  |
| timm_imagenet | vgg16_bn.tv_in1k | timm/vgg16_bn.tv_in1k | hf_id | image-classification | 0.138 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.7335 |  |  |
| timm_imagenet | crossvit_tiny_240.in1k | timm/crossvit_tiny_240.in1k | hf_id | image-classification | 0.007 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7335 |  |  |
| timm_imagenet | resnet34.tv_in1k | timm/resnet34.tv_in1k | hf_id | image-classification | 0.022 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.733 |  |  |
| timm_imagenet | resnet18.fb_swsl_ig1b_ft_in1k | timm/resnet18.fb_swsl_ig1b_ft_in1k | hf_id | image-classification | 0.012 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.7329 |  |  |
| timm_imagenet | convnext_zepto_rms_ols.ra4_e3600_r224_in1k | timm/convnext_zepto_rms_ols.ra4_e3600_r224_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2024-10-08 | imagenet_top1=0.7323 |  |  |
| timm_imagenet | cs3darknet_focus_s.ra4_e3600_r256_in1k | timm/cs3darknet_focus_s.ra4_e3600_r256_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2024-11-22 | imagenet_top1=0.7316 |  |  |
| timm_imagenet | convit_tiny.fb_in1k | timm/convit_tiny.fb_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7314 |  |  |
| timm_imagenet | skresnet18.ra_in1k | timm/skresnet18.ra_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-24 | imagenet_top1=0.7302 |  |  |
| timm_imagenet | semnasnet_075.rmsp_in1k | timm/semnasnet_075.rmsp_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2022-12-13 | imagenet_top1=0.73 |  |  |
| timm_imagenet | resnet34.a3_in1k | timm/resnet34.a3_in1k | hf_id | image-classification | 0.022 | apache-2.0 | 2023-04-05 | imagenet_top1=0.73 |  |  |
| timm_imagenet | pit_ti_224.in1k | timm/pit_ti_224.in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-26 | imagenet_top1=0.7293 |  |  |
| timm_imagenet | convnext_zepto_rms.ra4_e3600_r224_in1k | timm/convnext_zepto_rms.ra4_e3600_r224_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2024-09-30 | imagenet_top1=0.7282 |  |  |
| timm_imagenet | shvit_s1.in1k | timm/shvit_s1.in1k | hf_id | image-classification | 0.006 | mit | 2025-05-26 | imagenet_top1=0.7278 |  |  |
| timm_imagenet | resnet18.fb_ssl_yfcc100m_ft_in1k | timm/resnet18.fb_ssl_yfcc100m_ft_in1k | hf_id | image-classification | 0.012 | cc-by-nc-4.0 | 2023-04-05 | imagenet_top1=0.7264 |  |  |
| timm_imagenet | regnetx_004.pycls_in1k | timm/regnetx_004.pycls_in1k | hf_id | image-classification | 0.005 | mit | 2023-03-21 | imagenet_top1=0.7248 |  |  |
| timm_imagenet | repvgg_a0.rvgg_in1k | timm/repvgg_a0.rvgg_in1k | hf_id | image-classification | 0.009 | mit | 2023-08-23 | imagenet_top1=0.7243 |  |  |
| timm_imagenet | resnet18.a2_in1k | timm/resnet18.a2_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7236 |  |  |
| timm_imagenet | hrnet_w18_small.ms_in1k | timm/hrnet_w18_small.ms_in1k | hf_id | image-classification | 0.013 | mit | 2023-04-24 | imagenet_top1=0.7234 |  |  |
| timm_imagenet | xcit_nano_12_p16_224.fb_dist_in1k | timm/xcit_nano_12_p16_224.fb_dist_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.7232 |  |  |
| timm_imagenet | tf_mobilenetv3_large_minimal_100.in1k | timm/tf_mobilenetv3_large_minimal_100.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7227 |  |  |
| timm_imagenet | resnet14t.c3_in1k | timm/resnet14t.c3_in1k | hf_id | image-classification | 0.01 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7224 |  |  |
| timm_imagenet | repghostnet_080.in1k | timm/repghostnet_080.in1k | hf_id | image-classification | 0.003 | mit | 2023-08-19 | imagenet_top1=0.7224 |  |  |
| timm_imagenet | deit_tiny_patch16_224.fb_in1k | timm/deit_tiny_patch16_224.fb_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2023-03-28 | imagenet_top1=0.7219 |  |  |
| timm_imagenet | lcnet_100.ra2_in1k | timm/lcnet_100.ra2_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2022-12-16 | imagenet_top1=0.7213 |  |  |
| timm_imagenet | mixer_l16_224.goog_in21k_ft_in1k | timm/mixer_l16_224.goog_in21k_ft_in1k | hf_id | image-classification | 0.208 | apache-2.0 | 2023-03-27 | imagenet_top1=0.7208 |  |  |
| timm_imagenet | vit_tiny_r_s16_p8_224.augreg_in21k_ft_in1k | timm/vit_tiny_r_s16_p8_224.augreg_in21k_ft_in1k | hf_id | image-classification | 0.006 | apache-2.0 | 2022-12-23 | imagenet_top1=0.718 |  |  |
| timm_imagenet | fasternet_t0.in1k | timm/fasternet_t0.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2025-05-26 | imagenet_top1=0.7173 |  |  |
| timm_imagenet | vgg13_bn.tv_in1k | timm/vgg13_bn.tv_in1k | hf_id | image-classification | 0.133 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.7156 |  |  |
| timm_imagenet | mobileone_s0.apple_in1k | timm/mobileone_s0.apple_in1k | hf_id | image-classification | 0.005 | other | 2023-08-23 | imagenet_top1=0.714 |  |  |
| timm_imagenet | tinynet_c.in1k | timm/tinynet_c.in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-13 | imagenet_top1=0.7121 |  |  |
| timm_imagenet | resnet18.gluon_in1k | timm/resnet18.gluon_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-05 | imagenet_top1=0.7084 |  |  |
| timm_imagenet | efficientvit_m2.r224_in1k | timm/efficientvit_m2.r224_in1k | hf_id | image-classification | 0.004 | mit | 2023-08-18 | imagenet_top1=0.708 |  |  |
| timm_imagenet | pvt_v2_b0.in1k | timm/pvt_v2_b0.in1k | hf_id | image-classification | 0.004 | apache-2.0 | 2023-04-25 | imagenet_top1=0.7065 |  |  |
| timm_imagenet | vgg11_bn.tv_in1k | timm/vgg11_bn.tv_in1k | hf_id | image-classification | 0.133 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.7037 |  |  |
| timm_imagenet | regnety_002.pycls_in1k | timm/regnety_002.pycls_in1k | hf_id | image-classification | 0.003 | mit | 2023-03-21 | imagenet_top1=0.7029 |  |  |
| timm_imagenet | xcit_nano_12_p16_224.fb_in1k | timm/xcit_nano_12_p16_224.fb_in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2023-04-13 | imagenet_top1=0.6998 |  |  |
| timm_imagenet | vgg13.tv_in1k | timm/vgg13.tv_in1k | hf_id | image-classification | 0.133 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.6995 |  |  |
| timm_imagenet | resnet18.tv_in1k | timm/resnet18.tv_in1k | hf_id | image-classification | 0.012 | bsd-3-clause | 2023-04-05 | imagenet_top1=0.6975 |  |  |
| timm_imagenet | vgg11.tv_in1k | timm/vgg11.tv_in1k | hf_id | image-classification | 0.133 | bsd-3-clause | 2023-04-25 | imagenet_top1=0.6905 |  |  |
| timm_imagenet | repghostnet_058.in1k | timm/repghostnet_058.in1k | hf_id | image-classification | 0.003 | mit | 2023-08-19 | imagenet_top1=0.6894 |  |  |
| timm_imagenet | mobilevit_xxs.cvnets_in1k | timm/mobilevit_xxs.cvnets_in1k | hf_id | image-classification | 0.001 | other | 2023-04-24 | imagenet_top1=0.6894 |  |  |
| timm_imagenet | lcnet_075.ra2_in1k | timm/lcnet_075.ra2_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6879 |  |  |
| timm_imagenet | regnetx_002.pycls_in1k | timm/regnetx_002.pycls_in1k | hf_id | image-classification | 0.003 | mit | 2023-03-21 | imagenet_top1=0.6876 |  |  |
| timm_imagenet | resnet10t.c3_in1k | timm/resnet10t.c3_in1k | hf_id | image-classification | 0.005 | apache-2.0 | 2023-04-05 | imagenet_top1=0.6835 |  |  |
| timm_imagenet | efficientvit_m1.r224_in1k | timm/efficientvit_m1.r224_in1k | hf_id | image-classification | 0.003 | mit | 2023-08-18 | imagenet_top1=0.6834 |  |  |
| timm_imagenet | resnet18.a3_in1k | timm/resnet18.a3_in1k | hf_id | image-classification | 0.012 | apache-2.0 | 2023-04-05 | imagenet_top1=0.6825 |  |  |
| timm_imagenet | dla60x_c.in1k | timm/dla60x_c.in1k | hf_id | image-classification | 0.001 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.6793 |  |  |
| timm_imagenet | tf_mobilenetv3_small_100.in1k | timm/tf_mobilenetv3_small_100.in1k | hf_id | image-classification | 0.003 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6792 |  |  |
| timm_imagenet | repghostnet_050.in1k | timm/repghostnet_050.in1k | hf_id | image-classification | 0.002 | mit | 2023-08-19 | imagenet_top1=0.6698 |  |  |
| timm_imagenet | tinynet_d.in1k | timm/tinynet_d.in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-13 | imagenet_top1=0.6694 |  |  |
| timm_imagenet | mnasnet_small.lamb_in1k | timm/mnasnet_small.lamb_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-13 | imagenet_top1=0.662 |  |  |
| timm_imagenet | dla46x_c.in1k | timm/dla46x_c.in1k | hf_id | image-classification | 0.001 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.6601 |  |  |
| timm_imagenet | mobilenetv2_050.lamb_in1k | timm/mobilenetv2_050.lamb_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-13 | imagenet_top1=0.6593 |  |  |
| timm_imagenet | tf_mobilenetv3_small_075.in1k | timm/tf_mobilenetv3_small_075.in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6571 |  |  |
| timm_imagenet | mobilenetv3_small_075.lamb_in1k | timm/mobilenetv3_small_075.lamb_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6528 |  |  |
| timm_imagenet | dla46_c.in1k | timm/dla46_c.in1k | hf_id | image-classification | 0.001 | bsd-3-clause | 2023-04-24 | imagenet_top1=0.6488 |  |  |
| timm_imagenet | efficientvit_m0.r224_in1k | timm/efficientvit_m0.r224_in1k | hf_id | image-classification | 0.002 | mit | 2023-08-18 | imagenet_top1=0.633 |  |  |
| timm_imagenet | lcnet_050.ra2_in1k | timm/lcnet_050.ra2_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6314 |  |  |
| timm_imagenet | tf_mobilenetv3_small_minimal_100.in1k | timm/tf_mobilenetv3_small_minimal_100.in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.6289 |  |  |
| timm_imagenet | tinynet_e.in1k | timm/tinynet_e.in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-13 | imagenet_top1=0.5987 |  |  |
| timm_imagenet | mobilenetv3_small_050.lamb_in1k | timm/mobilenetv3_small_050.lamb_in1k | hf_id | image-classification | 0.002 | apache-2.0 | 2022-12-16 | imagenet_top1=0.5792 |  |  |
| timm_imagenet | test_vit3.r160_in1k | timm/test_vit3.r160_in1k | hf_id | image-classification | 0.001 | apache-2.0 | 2024-09-30 | imagenet_top1=0.5691 |  |  |
| timm_imagenet | test_convnext2.r160_in1k | timm/test_convnext2.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.5352 |  |  |
| timm_imagenet | test_convnext3.r160_in1k | timm/test_convnext3.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.533 |  |  |
| timm_imagenet | test_convnext.r160_in1k | timm/test_convnext.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.4777 |  |  |
| timm_imagenet | test_nfnet.r160_in1k | timm/test_nfnet.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.4763 |  |  |
| timm_imagenet | test_efficientnet.r160_in1k | timm/test_efficientnet.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-07-22 | imagenet_top1=0.4651 |  |  |
| timm_imagenet | test_efficientnet_evos.r160_in1k | timm/test_efficientnet_evos.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.465 |  |  |
| timm_imagenet | test_byobnet.r160_in1k | timm/test_byobnet.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-07-22 | imagenet_top1=0.4586 |  |  |
| timm_imagenet | test_efficientnet_ln.r160_in1k | timm/test_efficientnet_ln.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.4396 |  |  |
| timm_imagenet | test_efficientnet_gn.r160_in1k | timm/test_efficientnet_gn.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.4389 |  |  |
| timm_imagenet | test_vit2.r160_in1k | timm/test_vit2.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.4225 |  |  |
| timm_imagenet | test_resnet.r160_in1k | timm/test_resnet.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-09-22 | imagenet_top1=0.416 |  |  |
| timm_imagenet | test_vit.r160_in1k | timm/test_vit.r160_in1k | hf_id | image-classification | 0.0 | apache-2.0 | 2024-07-22 | imagenet_top1=0.4098 |  |  |
| videomme | Kangaroo (8B) | KangarooGroup/kangaroo | name_exact | video-text-to-text | 8.359 | apache-2.0 | 2024-07-11 |  |  |  |
| videomme | Video-CCAM (14B) | JaronTHU/Video-CCAM-9B | fuzzy_0.90 |  | 9.0 | mit | 2024-06-27 |  |  |  |
| videomme | Long-LLaVA (7B) | asp-prototyping/long-llava-qwen2-7b | hf_id |  | 7.936 | apache-2.0 | 2024-08-30 |  |  |  |
| videomme | Chat-UniVi-v1.5 (7B) | Chat-UniVi/Chat-UniVi-7B-v1.5 | fuzzy_0.93 | video-text-to-text | 7.0 | llama2 | 2024-04-12 |  |  |  |
| videomme | ShareGPT4Video (8B) | Lin-Chen/sharegpt4video-8b | fuzzy_0.93 | visual-question-answering | 8.355 | apache-2.0 | 2024-05-26 |  |  |  |
| voicebench | LFG-1 | OwOpeepeepoopoo/lfg1 | name_exact_of_3 | text-generation | 1.645 |  | 2024-04-08 |  |  |  |
| voicebench | GLM-4-Voice | zai-org/glm-4-voice-9b | fuzzy_0.90 |  | 9.543 |  | 2024-10-24 |  |  |  |
| voicebench | Megrez-3B-Omni | Infinigence/Megrez-3B-Omni | name_exact |  | 4.009 | apache-2.0 | 2024-12-16 |  |  |  |
| voicebench | Moshi | nu-dialogue/j-moshi | fuzzy_0.91 |  | 7.688 | cc-by-nc-4.0 | 2025-01-21 |  |  |  |

## Reference models to add (898)

| source | source_model | hf_id | how | pipeline_tag | params_b | license | created | scores | gguf_repos | tag_accepted |
|---|---|---|---|---|---|---|---|---|---|---|
| epoch_benchmarks | Flint | RecursiveSI/flint | name_exact | text-generation | 39.785 | apache-2.0 | 2026-10-21 | gpqa_diamond=0.7399 |  |  |
| epoch_benchmarks | Flint (Q4_1 GGUF) | RecursiveSI/flint | name_exact | text-generation | 39.785 | apache-2.0 | 2026-10-21 | gpqa_diamond=0.709 |  |  |
| epoch_benchmarks | QwQ-32B | Qwen/QwQ-32B | name_exact | text-generation | 32.764 | apache-2.0 | 2025-03-05 | gpqa_diamond=0.6534 |  |  |
| epoch_benchmarks | Qwen3-235B-A22B-Thinking (Jul 2025) | Qwen/Qwen3-VL-235B-A22B-Thinking | fuzzy_0.95 | image-text-to-text | 235.67 | apache-2.0 | 2025-09-22 | gpqa_diamond=0.8005 |  |  |
| epoch_benchmarks | Yi-1.5-34B | 01-ai/Yi-1.5-34B | name_exact | text-generation | 34.389 | apache-2.0 | 2024-05-11 | gpqa_diamond=0.3198 |  |  |
| epoch_benchmarks | Qwen2-72B | Qwen/Qwen2-72B | name_exact | text-generation | 72.706 | other | 2024-05-22 | gpqa_diamond=0.4078 |  |  |
| epoch_benchmarks | Qwen1.5-72B | Qwen/Qwen1.5-72B | name_exact | text-generation | 72.288 | other | 2024-01-23 | gpqa_diamond=0.2882 |  |  |
| epoch_benchmarks | Qwen1.5-32B | Qwen/Qwen1.5-32B | name_exact | text-generation | 32.512 | other | 2024-04-01 | gpqa_diamond=0.3074 |  |  |
| epoch_benchmarks | Hermes 2 Theta Llama-3 70B | NousResearch/Hermes-2-Theta-Llama-3-70B | name_exact | text-generation | 70.554 | llama3 | 2024-06-14 | gpqa_diamond=0.3747 |  |  |
| epoch_benchmarks | WizardLM-2 8x22B | alpindale/WizardLM-2-8x22B | name_exact_of_4 | text-generation | 140.621 | apache-2.0 | 2024-04-16 | gpqa_diamond=0.4343 |  |  |
| epoch_benchmarks | Llama 3.2 90B | iallbeback/llama_3.2_90b | fuzzy_0.92 |  | 90.0 |  | 2024-11-03 | gpqa_diamond=0.4104 |  |  |
| lmarena | MiMo-V2.5-Pro | XiaomiMiMo/MiMo-V2.5-Pro | name_exact_of_20 | text-generation | 1023.183 | mit | 2026-04-27 | lmarena_text=1464 |  |  |
| lmarena | GLM-4.6 | zai-org/GLM-4.6 | name_exact_of_2 | text-generation | 356.786 | mit | 2025-09-29 | lmarena_text=1440 |  |  |
| lmarena | MiMo-V2.5 | XiaomiMiMo/MiMo-V2.5 | name_exact | text-generation | 310.756 | mit | 2026-04-27 | lmarena_text=1428 |  |  |
| lmarena | Beam 1.0 501B A23B | reflection/Beam-1.0-501B-A23B | name_exact_of_5 | text-generation | 501.268 | apache-2.0 | 2026-10-07 | lmarena_text=1424 |  |  |
| lmarena | LongCat-Flash-Chat | meituan-longcat/LongCat-Flash-Chat | name_exact_of_2 | text-generation | 561.863 | mit | 2025-08-29 | lmarena_text=1423 |  |  |
| lmarena | Mistral Medium 3.5 | axolotl-ai-co/Mistral-Medium-3.5-128B-BF16 | fuzzy_0.89 |  | 127.704 | other | 2026-04-24 | lmarena_text=1421 |  |  |
| lmarena | DeepSeek-V3.1 | unsloth/DeepSeek-V3.1-BF16 | name_exact | text-generation | 684.49 | mit | 2025-08-21 | lmarena_text=1420 |  |  |
| lmarena | DeepSeek-V3.1-Terminus (Thinking) | unsloth/DeepSeek-V3.1-Terminus-BF16 | name_exact | text-generation | 684.49 | mit | 2025-09-22 | lmarena_text=1419 |  |  |
| lmarena | Qwen3-235B-A22B-Instruct (2507) | Qwen/Qwen3-235B-A22B-Instruct-2507 | name_exact_of_2 | text-generation | 235.094 | apache-2.0 | 2025-07-21 | lmarena_text=1419 |  |  |
| lmarena | DeepSeek-V3.1-Terminus | unsloth/DeepSeek-V3.1-Terminus-BF16 | name_exact | text-generation | 684.49 | mit | 2025-09-22 | lmarena_text=1418 |  |  |
| lmarena | DeepSeek-V3.1 (Thinking) | unsloth/DeepSeek-V3.1-BF16 | name_exact | text-generation | 684.49 | mit | 2025-08-21 | lmarena_text=1417 |  |  |
| lmarena | Qwen3-235B-A22B-Thinking (2507) | Qwen/Qwen3-235B-A22B-Thinking-2507 | name_exact_of_2 | text-generation | 235.094 | apache-2.0 | 2025-07-25 | lmarena_text=1415 |  |  |
| lmarena | MiMo-V2-Flash (Non-Thinking) | XiaomiMiMo/MiMo-V2-Flash | name_exact | text-generation | 309.767 | mit | 2025-12-16 | lmarena_text=1411 |  |  |
| lmarena | Qwen3-VL-235B-A22B-Thinking | Qwen/Qwen3-VL-235B-A22B-Thinking | name_exact | image-text-to-text | 235.67 | apache-2.0 | 2025-09-22 | lmarena_text=1401 |  |  |
| lmarena | MiMo-V2-Flash (Thinking) | XiaomiMiMo/MiMo-V2-Flash | name_exact | text-generation | 309.767 | mit | 2025-12-16 | lmarena_text=1395 |  |  |
| lmarena | GLM-4.6V | zai-org/GLM-4.6V | name_exact_of_2 | image-text-to-text | 107.711 | mit | 2025-12-07 | lmarena_text=1376 |  |  |
| lmarena | gpt-oss-120b | lmsys/gpt-oss-120b-bf16 | name_exact_of_2 |  | 116.829 |  | 2025-08-05 | lmarena_text=1365 |  |  |
| lmarena | Ling-flash-2.0 | inclusionAI/Ling-flash-2.0 | name_exact | text-generation | 102.89 | mit | 2025-09-17 | lmarena_text=1361 |  |  |
| lmarena | Granite 4.2 30B | ibm-granite/granite-4.2-30b | name_exact | text-generation | 29.277 | apache-2.0 | 2026-08-07 | lmarena_text=1361 |  |  |
| lmarena | INTELLECT-3 | PrimeIntellect/INTELLECT-3 | name_exact | text-generation | 106.852 | mit | 2025-11-26 | lmarena_text=1356 |  |  |
| lmarena | Trinity Large Thinking | arcee-ai/Trinity-Large-Thinking | name_exact_of_5 | text-generation | 398.635 | other | 2026-04-01 | lmarena_text=1340 |  |  |
| lmarena | Ring-flash-2.0 | inclusionAI/Ring-flash-2.0 | name_exact | text-generation | 102.89 | mit | 2025-09-19 | lmarena_text=1334 |  |  |
| lmarena | QwQ-32B | Qwen/QwQ-32B | name_exact | text-generation | 32.764 | apache-2.0 | 2025-03-05 | lmarena_text=1329 |  |  |
| lmarena | Llama 3.1 Nemotron Ultra 253B v1 | nvidia/Llama-3_1-Nemotron-Ultra-253B-v1 | name_exact_of_5 | text-generation | 253.401 | other | 2025-04-07 | lmarena_text=1319 |  |  |
| lmarena | Olmo 3.1 32B Instruct | allenai/Olmo-3.1-32B-Instruct | name_exact | text-generation | 32.234 | apache-2.0 | 2025-12-10 | lmarena_text=1311 |  |  |
| lmarena | Llama 3.3 Nemotron Super 49B v1 | nvidia/Llama-3_3-Nemotron-Super-49B-v1 | name_exact_of_2 | text-generation | 49.867 | other | 2025-03-16 | lmarena_text=1308 |  |  |
| lmarena | Olmo 3 32B Think | allenai/Olmo-3-32B-Think | name_exact | text-generation | 32.234 | apache-2.0 | 2025-11-19 | lmarena_text=1299 |  |  |
| lmarena | DeepSeek-V2.5 (1210) | deepseek-ai/DeepSeek-V2.5-1210 | name_exact | text-generation | 235.741 | other | 2024-12-10 | lmarena_text=1294 |  |  |
| lmarena | Athene V2 Chat | Nexusflow/Athene-V2-Chat | name_exact | text-generation | 72.706 | other | 2024-11-12 | lmarena_text=1291 |  |  |
| lmarena | Mistral Small 3.1 24B Instruct (2503) | mistralai/Mistral-Small-3.1-24B-Instruct-2503 | name_exact |  | 24.011 | apache-2.0 | 2025-03-11 | lmarena_text=1277 |  |  |
| lmarena | DeepSeek-V2.5 | deepseek-ai/DeepSeek-V2.5 | name_exact_of_2 | text-generation | 235.741 | other | 2024-09-05 | lmarena_text=1271 |  |  |
| lmarena | Olmo 3.1 32B Think | allenai/Olmo-3.1-32B-Think | name_exact_of_3 | text-generation | 32.234 | apache-2.0 | 2025-12-10 | lmarena_text=1271 |  |  |
| lmarena | Granite-4.0-H-Small | ibm-granite/granite-4.0-h-small | name_exact | text-generation | 32.207 | apache-2.0 | 2025-09-16 | lmarena_text=1241 |  |  |
| lmarena | Mistral Small 24B Instruct (2501) | mistralai/Mistral-Small-24B-Instruct-2501 | name_exact |  | 23.572 | apache-2.0 | 2025-01-28 | lmarena_text=1234 |  |  |
| lmarena | Llama 3.1 Nemotron 51B Instruct | nvidia/Llama-3_1-Nemotron-51B-Instruct | name_exact | text-generation | 51.501 | other | 2024-09-22 | lmarena_text=1228 |  |  |
| lmarena | Nemotron-4 340B Instruct | nvidia/Nemotron-4-340B-Instruct | name_exact_of_4 |  | 340.0 | other | 2024-06-13 | lmarena_text=1225 |  |  |
| lmarena | Qwen1.5-110B-Chat | Qwen/Qwen1.5-110B-Chat | name_exact_of_2 | text-generation | 111.21 | other | 2024-04-25 | lmarena_text=1175 |  |  |
| lmarena | Yi 1.5 34B Chat | 01-ai/Yi-1.5-34B-Chat | name_exact | text-generation | 34.389 | apache-2.0 | 2024-05-10 | lmarena_text=1173 |  |  |
| lmarena | Qwen1.5-72B-Chat | Qwen/Qwen1.5-72B-Chat | name_exact | text-generation | 72.288 | other | 2024-01-30 | lmarena_text=1166 |  |  |
| lmarena | Mixtral 8x22B Instruct v0.1 | mistralai/Mixtral-8x22B-Instruct-v0.1 | name_exact_of_7 |  | 140.63 | apache-2.0 | 2024-04-16 | lmarena_text=1162 |  |  |
| lmarena | QwQ-32B-Preview | Qwen/QwQ-32B-Preview | name_exact | text-generation | 32.764 | apache-2.0 | 2024-11-27 | lmarena_text=1162 |  |  |
| lmarena | Zephyr ORPO 141B A35B v0.1 | HuggingFaceH4/zephyr-orpo-141b-A35b-v0.1 | name_exact | text-generation | 140.621 | apache-2.0 | 2024-04-10 | lmarena_text=1144 |  |  |
| lmarena | Qwen1.5-32B-Chat | Qwen/Qwen1.5-32B-Chat | name_exact | text-generation | 32.512 | other | 2024-04-03 | lmarena_text=1137 |  |  |
| lmarena | Mixtral 8x7B Instruct v0.1 | mistralai/Mixtral-8x7B-Instruct-v0.1 | name_exact_of_2 |  | 46.703 | apache-2.0 | 2023-12-10 | lmarena_text=1132 |  |  |
| lmarena | Yi 34B Chat | 01-ai/Yi-34B-Chat | name_exact | text-generation | 34.389 | apache-2.0 | 2023-11-22 | lmarena_text=1128 |  |  |
| lmarena | Qwen1.5-14B-Chat | Qwen/Qwen1.5-14B-Chat | name_exact_of_2 | text-generation | 14.167 | other | 2024-01-30 | lmarena_text=1128 |  |  |
| lmarena | Tulu 2 DPO 70B | allenai/tulu-2-dpo-70b | name_exact | text-generation | 68.977 | other | 2023-11-12 | lmarena_text=1121 |  |  |
| lmarena | Llama 2 70B Chat | quantumaikr/llama-2-70B-chat | name_exact | text-generation | 68.977 | cc-by-nc-4.0 | 2023-09-05 | lmarena_text=1115 |  |  |
| lmarena | Nous Hermes 2 Mixtral 8x7B DPO | NousResearch/Nous-Hermes-2-Mixtral-8x7B-DPO | name_exact_of_3 | text-generation | 46.703 | apache-2.0 | 2024-01-11 | lmarena_text=1112 |  |  |
| lmarena | Snowflake Arctic Instruct | Snowflake/snowflake-arctic-instruct | name_exact_of_2 | text-generation | 478.585 | apache-2.0 | 2024-04-21 | lmarena_text=1101 |  |  |
| lmarena | Llama 2 70B SteerLM Chat | nvidia/Llama2-70B-SteerLM-Chat | name_exact | text-generation | 70.0 | llama2 | 2023-11-22 | lmarena_text=1098 |  |  |
| lmarena | SOLAR 10.7B Instruct v1.0 | upstage/SOLAR-10.7B-Instruct-v1.0 | name_exact_of_2 | text-generation | 10.732 | cc-by-nc-4.0 | 2023-12-12 | lmarena_text=1083 |  |  |
| lmarena | Code Llama 34B Instruct | codellama/CodeLlama-34b-Instruct-hf | name_exact_of_7 | text-generation | 33.744 | llama2 | 2023-08-24 | lmarena_text=1065 |  |  |
| lmarena | Code Llama 70B Instruct | EricVolvo/CodeLlama-70b-Instruct | name_exact | text-generation | 70.0 | apache-2.0 | 2024-04-19 | lmarena_text=1057 |  |  |
| lmarena | Guanaco 33B | timdettmers/guanaco-33b | name_exact |  | 33.0 |  | 2023-05-22 | lmarena_text=1053 |  |  |
| lmarena | Qwen-14B-Chat | Qwen/Qwen-14B-Chat | name_exact | text-generation | 14.167 |  | 2023-09-24 | lmarena_text=1051 |  |  |
| lmarena | Koala 13B | tahercoolguy/koala_13b | fuzzy_0.94 |  | 13.0 | apache-2.0 | 2023-04-15 | lmarena_text=989.6 |  |  |
| lmarena | GPT4All 13B Snoozy | nomic-ai/gpt4all-13b-snoozy | name_exact | text-generation | 13.0 | gpl | 2023-04-24 | lmarena_text=956.2 |  |  |
| lmarena | RWKV-4 Raven 14B | plabadens/rwkv-4-raven-14b | name_exact | text-generation | 14.0 |  | 2023-05-24 | lmarena_text=948.4 |  |  |
| lmarena | Alpaca 13B | Dogge/alpaca-13b | name_exact_of_2 | text-generation | 13.0 | mit | 2023-03-18 | lmarena_text=932.8 |  |  |
| lmarena | LLaMA 13B | huggyllama/llama-13b | name_exact | text-generation | 13.016 | other | 2023-04-03 | lmarena_text=833.5 |  |  |
| lmarena | Cosmos3-Super-Text2Image (Agentic) | nvidia/Cosmos3-Super-Text2Image | name_exact_of_3 | text-to-image | 64.594 | other | 2026-05-28 | t2i_arena=1164 |  |  |
| lmarena | Cosmos3-Super-Text2Image | nvidia/Cosmos3-Super-Text2Image | name_exact_of_3 | text-to-image | 64.594 | other | 2026-05-28 | t2i_arena=1149 |  |  |
| lmarena | HunyuanImage 3.0 Instruct | tencent/HunyuanImage-3.0-Instruct | name_exact_of_2 | image-to-image | 83.009 | other | 2025-09-25 | edit_arena=1301 |  |  |
| openvlm | InternVL-Chat-V1.5 | OpenGVLab/InternVL-Chat-V1-5 | fuzzy_0.97 | image-text-to-text | 25.514 | mit | 2024-04-18 |  |  |  |
| openvlm | XVERSE-V-13B | xverse/XVERSE-V-13B | name_exact |  | 13.0 | apache-2.0 | 2024-04-23 |  |  |  |
| openvlm | LLaVA-InternLM2-20B (QLoRA) | xtuner/llava-internlm2-20b | name_exact | image-text-to-text | 20.0 |  | 2024-01-16 |  |  |  |
| openvlm | ShareGPT4V-13B | Lin-Chen/ShareGPT4V-13B | name_exact | text-generation | 13.0 |  | 2023-12-14 |  |  |  |
| openvlm | LLaVA-v1.5-13B | liuhaotian/llava-v1.5-13b | name_exact_of_5 | image-text-to-text | 13.0 |  | 2023-10-05 |  |  |  |
| openvlm | LLaVA-v1.5-13B (QLoRA) | liuhaotian/llava-v1.5-13b | name_exact_of_5 | image-text-to-text | 13.0 |  | 2023-10-05 |  |  |  |
| openvlm | LLaVA-Next-Qwen-32B | lmms-lab/llava-next-qwen-32b | name_exact_of_2 | text-generation | 32.942 | apache-2.0 | 2024-07-16 |  |  |  |
| openvlm | Ovis2-16B | ATH-MaaS/Ovis2-16B | hf_id | image-text-to-text | 16.19 | apache-2.0 | 2025-02-10 |  |  |  |
| openvlm | Ovis2-34B | ATH-MaaS/Ovis2-34B | hf_id | image-text-to-text | 34.873 | apache-2.0 | 2025-02-10 |  |  |  |
| openvlm | Qwen2.5-VL-72B | Qwen/Qwen2.5-VL-72B-Instruct | hf_id | image-text-to-text | 73.411 | other | 2025-01-27 |  |  |  |
| openvlm | Kimi-VL-A3B-Instruct | moonshotai/Kimi-VL-A3B-Instruct | hf_id | image-text-to-text | 16.408 | mit | 2025-04-09 |  |  |  |
| openvlm | InternVL3-14B | OpenGVLab/InternVL3-14B | hf_id | image-text-to-text | 15.117 | apache-2.0 | 2025-04-10 |  |  |  |
| openvlm | InternVL3-38B | OpenGVLab/InternVL3-38B | hf_id | image-text-to-text | 38.388 | apache-2.0 | 2025-04-10 |  |  |  |
| openvlm | InternVL3-78B | OpenGVLab/InternVL3-78B | hf_id | image-text-to-text | 78.408 | other | 2025-04-10 |  |  |  |
| openvlm | Kimi-VL-A3B-Thinking | moonshotai/Kimi-VL-A3B-Thinking | hf_id | image-text-to-text | 16.408 | mit | 2025-04-09 |  |  |  |
| openvlm | Kimi-VL-A3B-Thinking-2506 | moonshotai/Kimi-VL-A3B-Thinking-2506 | hf_id | image-text-to-text | 16.408 | mit | 2025-06-21 |  |  |  |
| openvlm | VARCO-VISION-2.0-14B | NCSOFT/VARCO-VISION-2.0-14B | hf_id | image-text-to-text | 15.196 | cc-by-nc-4.0 | 2025-07-08 |  |  |  |
| vbench | Step-Video-TI2V | stepfun-ai/stepvideo-ti2v | name_exact | image-to-video | 29.382 | mit | 2025-03-13 |  |  |  |
| bigcodebench | StarCoder2-15B-Instruct-v0.1 | bigcode/starcoder2-15b-instruct-v0.1 | hf_id | text-generation | 15.958 | bigcode-openrail-m | 2024-04-23 |  |  |  |
| bigcodebench | CodeLlama-13B-Base | codellama/CodeLlama-13b-hf | hf_id | text-generation | 13.016 | llama2 | 2023-08-24 |  |  |  |
| bigcodebench | CodeLlama-13B-Instruct | codellama/CodeLlama-13b-Instruct-hf | hf_id | text-generation | 13.016 | llama2 | 2023-08-24 |  |  |  |
| bigcodebench | Mixtral-8x22B-Base | mistralai/Mixtral-8x22B-v0.1 | hf_id |  | 140.621 | apache-2.0 | 2024-04-16 |  |  |  |
| bigcodebench | Mixtral-8x22B-Instruct | mistralai/Mixtral-8x22B-Instruct-v0.1 | hf_id |  | 140.63 | apache-2.0 | 2024-04-16 |  |  |  |
| bigcodebench | CodeLlama-34B-Base | codellama/CodeLlama-34b-hf | hf_id | text-generation | 33.744 | llama2 | 2023-08-24 |  |  |  |
| bigcodebench | CodeLlama-34B-Instruct | codellama/CodeLlama-34b-Instruct-hf | hf_id | text-generation | 33.744 | llama2 | 2023-08-24 |  |  |  |
| bigcodebench | CodeLlama-70B-Base | codellama/CodeLlama-70b-hf | hf_id | text-generation | 68.977 | llama2 | 2024-01-29 |  |  |  |
| bigcodebench | CodeLlama-70B-Instruct | codellama/CodeLlama-70b-Instruct-hf | hf_id | text-generation | 68.977 | llama2 | 2024-01-29 |  |  |  |
| bigcodebench | Qwen1.5-110B-Chat | Qwen/Qwen1.5-110B-Chat | hf_id | text-generation | 111.21 | other | 2024-04-25 |  |  |  |
| bigcodebench | Qwen1.5-72B-Chat | Qwen/Qwen1.5-72B-Chat | hf_id | text-generation | 72.288 | other | 2024-01-30 |  |  |  |
| bigcodebench | Qwen1.5-32B-Chat | Qwen/Qwen1.5-32B-Chat | hf_id | text-generation | 32.512 | other | 2024-04-03 |  |  |  |
| bigcodebench | DeepSeek-V2-Chat | deepseek-ai/DeepSeek-V2-Chat | hf_id | text-generation | 235.741 | other | 2024-04-28 |  |  |  |
| bigcodebench | DeepSeek-Coder-33B-Base | deepseek-ai/deepseek-coder-33b-base | hf_id | text-generation | 33.343 | other | 2023-10-28 |  |  |  |
| bigcodebench | DeepSeek-Coder-33B-Instruct | deepseek-ai/deepseek-coder-33b-instruct | hf_id | text-generation | 33.343 | other | 2023-11-01 |  |  |  |
| bigcodebench | Granite-Code-20B-Instruct | ibm-granite/granite-20b-code-instruct-8k | hf_id | text-generation | 20.067 | apache-2.0 | 2024-04-26 |  |  |  |
| bigcodebench | Granite-Code-34B-Instruct | ibm-granite/granite-34b-code-instruct-8k | hf_id | text-generation | 33.716 | apache-2.0 | 2024-04-26 |  |  |  |
| bigcodebench | Granite-Code-20B-Base | ibm-granite/granite-20b-code-base-8k | hf_id | text-generation | 20.067 | apache-2.0 | 2024-04-21 |  |  |  |
| bigcodebench | Granite-Code-34B-Base | ibm-granite/granite-34b-code-base-8k | hf_id | text-generation | 33.716 | apache-2.0 | 2024-04-21 |  |  |  |
| bigcodebench | Yi-1.5-34B-Chat | 01-ai/Yi-1.5-34B-Chat | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-10 |  |  |  |
| bigcodebench | Yi-1.5-34B | 01-ai/Yi-1.5-34B | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-11 |  |  |  |
| bigcodebench | Qwen2-57B-A14B | Qwen/Qwen2-57B-A14B | hf_id | text-generation | 57.409 | apache-2.0 | 2024-05-22 |  |  |  |
| bigcodebench | Qwen2-72B-Chat | Qwen/Qwen2-72B-Instruct | hf_id | text-generation | 72.706 | other | 2024-05-28 |  |  |  |
| bigcodebench | OpenCodeInterpreter-DS-33B | m-a-p/OpenCodeInterpreter-DS-33B | hf_id | text-generation | 33.0 | apache-2.0 | 2024-02-19 |  |  |  |
| bigcodebench | Phi-3-Medium-128K-Instruct | microsoft/Phi-3-medium-128k-instruct | hf_id | text-generation | 13.96 | mit | 2024-05-07 |  |  |  |
| bigcodebench | Codestral-22B-v0.1 | mistralai/Codestral-22B-v0.1 | hf_id |  | 22.247 | other | 2024-05-29 |  |  |  |
| bigcodebench | DeepSeek-Coder-V2-Instruct | deepseek-ai/DeepSeek-Coder-V2-Instruct | hf_id | text-generation | 235.741 | other | 2024-06-14 |  |  |  |
| bigcodebench | DeepSeek-Coder-V2-Lite-Base | deepseek-ai/DeepSeek-Coder-V2-Lite-Base | hf_id | text-generation | 15.706 | other | 2024-06-14 |  |  |  |
| bigcodebench | Hermes-2-Theta-Llama-3-70B | NousResearch/Hermes-2-Theta-Llama-3-70B | hf_id | text-generation | 70.554 | llama3 | 2024-06-14 |  |  |  |
| bigcodebench | AutoCoder | Bin12345/AutoCoder | hf_id | text-generation | 33.343 | apache-2.0 | 2024-05-13 |  |  |  |
| bigcodebench | ReflectionCoder-DS-33B | SenseLLM/ReflectionCoder-DS-33B | hf_id | text-generation | 33.34 | apache-2.0 | 2024-05-28 |  |  |  |
| bigcodebench | ReflectionCoder-CL-34B | SenseLLM/ReflectionCoder-CL-34B | hf_id | text-generation | 33.744 | apache-2.0 | 2024-05-28 |  |  |  |
| bigcodebench | Hermes-2-Pro-Llama-3-70B | NousResearch/Hermes-2-Pro-Llama-3-70B | hf_id | text-generation | 70.554 |  | 2024-06-25 |  |  |  |
| bigcodebench | Phind-CodeLlama-34B-v2 | Phind/Phind-CodeLlama-34B-v2 | hf_id | text-generation | 34.0 | llama2 | 2023-08-28 |  |  |  |
| bigcodebench | Athene-70B | Nexusflow/Athene-70B | hf_id | text-generation | 70.554 | other | 2024-07-19 |  |  |  |
| bigcodebench | Llama-3-70B-Synthia-v3.5 | migtissera/Llama-3-70B-Synthia-v3.5 | hf_id | text-generation | 70.554 | llama3 | 2024-05-26 |  |  |  |
| bigcodebench | Tess-v2.5.2-Qwen2-72B | migtissera/Tess-v2.5.2-Qwen2-72B | hf_id | text-generation | 72.0 | other | 2024-06-13 |  |  |  |
| bigcodebench | WhiteRabbitNeo-33B-v1.5 | WhiteRabbitNeo/WhiteRabbitNeo-33B-v1.5 | hf_id | text-generation | 33.343 | other | 2024-02-09 |  |  |  |
| bigcodebench | Mistral-Small-Instruct-2409 | mistralai/Mistral-Small-Instruct-2409 | hf_id |  | 22.247 | other | 2024-09-17 |  |  |  |
| bigcodebench | Llama-3.1-Nemotron-70B-Instruct | nvidia/Llama-3.1-Nemotron-70B-Instruct-HF | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-12 |  |  |  |
| bigcodebench | Athene-V2-Agent | Nexusflow/Athene-V2-Agent | hf_id | text-generation | 72.7 | other | 2024-11-12 |  |  |  |
| bigcodebench | Athene-V2-Chat | Nexusflow/Athene-V2-Chat | hf_id | text-generation | 72.706 | other | 2024-11-12 |  |  |  |
| bigcodebench | DeepSeek-V2.5-1210 | deepseek-ai/DeepSeek-V2.5-1210 | name_exact | text-generation | 235.741 | other | 2024-12-10 |  |  |  |
| bigcodebench | Mistral-Small-24B-Instruct-2501 | mistralai/Mistral-Small-24B-Instruct-2501 | hf_id |  | 23.572 | apache-2.0 | 2025-01-28 |  |  |  |
| bigcodebench | Sky-T1-32B-Flash | NovaSky-AI/Sky-T1-32B-Flash | hf_id | text-generation | 32.764 | apache-2.0 | 2025-01-23 |  |  |  |
| bigcodebench | Sky-T1-32B-Preview | NovaSky-AI/Sky-T1-32B-Preview | hf_id | text-generation | 32.764 | apache-2.0 | 2025-01-07 |  |  |  |
| bigcodebench | QwQ-32B-Preview | Qwen/QwQ-32B-Preview | hf_id | text-generation | 32.764 | apache-2.0 | 2024-11-27 |  |  |  |
| bigcodebench | KwaiCoder-23B-A4B-v1 | Kwaipilot/KwaiCoder-23B-A4B-v1 | hf_id | text-generation | 23.253 | mit | 2025-01-22 |  |  |  |
| bigcodebench | DeepCoder-14B-Preview | agentica-org/DeepCoder-14B-Preview | hf_id | text-generation | 14.77 | mit | 2025-04-07 |  |  |  |
| longbench_v2 | Qwen3-235B-A22B-Thinking-2507 (2025-07-25) | Qwen/Qwen3-235B-A22B-Thinking-2507 | hf_id | text-generation | 235.094 | apache-2.0 | 2025-07-25 |  |  |  |
| longbench_v2 | Qwen3-235B-A22B-Instruct-2507 (2025-07-22) | Qwen/Qwen3-235B-A22B-Instruct-2507 | hf_id | text-generation | 235.094 | apache-2.0 | 2025-07-21 |  |  |  |
| longbench_v2 | MiniMax-Text-01 (2025-01-15) | MiniMaxAI/MiniMax-Text-01 | hf_id | text-generation | 456.09 |  | 2025-01-12 |  |  |  |
| longbench_v2 | QwQ-32B (2025-03-06) | Qwen/QwQ-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2025-03-05 |  |  |  |
| longbench_v2 | Mistral Large 24.11 (2024-11-24) | mistralai/Mistral-Large-Instruct-2411 | hf_id |  | 122.61 | other | 2024-11-14 |  |  |  |
| longbench_v2 | Nemotron 70B (2024-10-15) | nvidia/Llama-3.1-Nemotron-70B-Instruct-HF | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-12 |  |  |  |
| omnibench | Baichuan-Omni (7B) | baichuan-inc/Baichuan-Omni-1d5 | fuzzy_0.89 |  | 11.022 | apache-2.0 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v4-12B | grimjim/Magnolia-v4-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-01-11 |  |  |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v5a-12B | grimjim/Magnolia-v5a-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-02-21 |  |  |  |
| open_llm_leaderboard_v2 | haoranxu/ALMA-13B-R | haoranxu/ALMA-13B-R | hf_id | text-generation | 13.016 | mit | 2024-01-17 |  |  |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v3-12B | grimjim/Magnolia-v3-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-11 |  |  |  |
| open_llm_leaderboard_v2 | huihui-ai/QwQ-32B-Coder-Fusion-9010 | huihui-ai/QwQ-32B-Coder-Fusion-9010 | hf_id | text-generation | 32.764 | apache-2.0 | 2024-11-29 |  |  |  |
| open_llm_leaderboard_v2 | huihui-ai/Qwen2.5-72B-Instruct-abliterated | huihui-ai/Qwen2.5-72B-Instruct-abliterated | hf_id | text-generation | 72.706 | other | 2024-10-26 |  |  |  |
| open_llm_leaderboard_v2 | flammenai/Llama3.1-Flammades-70B | flammenai/Llama3.1-Flammades-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-12 |  |  |  |
| open_llm_leaderboard_v2 | flammenai/Mahou-1.5-llama3.1-70B | flammenai/Mahou-1.5-llama3.1-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-14 |  |  |  |
| open_llm_leaderboard_v2 | flammenai/Mahou-1.5-mistral-nemo-12B | flammenai/Mahou-1.5-mistral-nemo-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | fluently-lm/FluentlyLM-Prinum | fluently/FluentlyQwen2.5-32B | hf_id | text-generation | 32.764 | mit | 2025-02-16 |  |  |  |
| open_llm_leaderboard_v2 | gbueno86/Brinebreath-Llama-3.1-70B | gbueno86/Brinebreath-Llama-3.1-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-08-23 |  |  |  |
| open_llm_leaderboard_v2 | gbueno86/Meta-LLama-3-Cat-Smaug-LLama-70b | gbueno86/Meta-LLama-3-Cat-Smaug-LLama-70b | hf_id | text-generation | 70.554 | llama3 | 2024-05-24 |  |  |  |
| open_llm_leaderboard_v2 | gmonsoon/SahabatAI-Llama-11B-Test | legacymodel/SahabatAI-Llama-11B-Test | hf_id |  | 11.52 | llama3 | 2024-11-22 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/Falcon3-MoE-2x7B-Insruct | ehristoforu/Falcon3-MoE-2x7B-Insruct | hf_id | text-generation | 13.401 | other | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/tmoe | ehristoforu/tmoe | hf_id |  | 11.026 | apache-2.0 | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/tmoe-v2 | ehristoforu/tmoe-v2 | hf_id | text-generation | 11.026 | apache-2.0 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | elinas/Chronos-Gold-12B-1.0 | elinas/Chronos-Gold-12B-1.0 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | failspy/Meta-Llama-3-70B-Instruct-abliterated-v3.5 | failspy/Meta-Llama-3-70B-Instruct-abliterated-v3.5 | hf_id | text-generation | 70.554 | llama3 | 2024-05-28 |  |  |  |
| open_llm_leaderboard_v2 | failspy/Phi-3-medium-4k-instruct-abliterated-v3 | failspy/Phi-3-medium-4k-instruct-abliterated-v3 | hf_id | text-generation | 13.96 | mit | 2024-05-22 |  |  |  |
| open_llm_leaderboard_v2 | failspy/llama-3-70B-Instruct-abliterated | failspy/llama-3-70B-Instruct-abliterated | hf_id | text-generation | 70.554 | llama3 | 2024-05-07 |  |  |  |
| open_llm_leaderboard_v2 | fblgit/TheBeagle-v2beta-32B-MGS | fblgit/TheBeagle-v2beta-32B-MGS | hf_id | text-generation | 32.764 | other | 2024-10-20 |  |  |  |
| open_llm_leaderboard_v2 | fblgit/UNA-SimpleSmaug-34b-v1beta | fblgit/UNA-SimpleSmaug-34b-v1beta | hf_id | text-generation | 34.389 | apache-2.0 | 2024-02-05 |  |  |  |
| open_llm_leaderboard_v2 | fblgit/UNA-ThePitbull-21.4B-v2 | fblgit/UNA-ThePitbull-21.4B-v2 | hf_id | text-generation | 21.421 | afl-3.0 | 2024-05-28 |  |  |  |
| open_llm_leaderboard_v2 | grimjim/Magnolia-v2-12B | grimjim/Magnolia-v2-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-05 |  |  |  |
| open_llm_leaderboard_v2 | lemon07r/Gemma-2-Ataraxy-9B | lemon07r/Gemma-2-Ataraxy-9B | hf_id | text-generation | 10.159 | gemma | 2024-08-14 |  |  |  |
| open_llm_leaderboard_v2 | lemon07r/Gemma-2-Ataraxy-v4d-9B | lemon07r/Gemma-2-Ataraxy-v4d-9B | hf_id | text-generation | 10.159 | gemma | 2024-10-25 |  |  |  |
| open_llm_leaderboard_v2 | jsfs11/MixtureofMerges-MoE-4x7b-v4 | jsfs11/MixtureofMerges-MoE-4x7b-v4 | hf_id | text-generation | 24.154 | apache-2.0 | 2024-02-11 |  |  |  |
| open_llm_leaderboard_v2 | jsfs11/MixtureofMerges-MoE-4x7b-v5 | jsfs11/MixtureofMerges-MoE-4x7b-v5 | hf_id | text-generation | 24.154 | apache-2.0 | 2024-02-25 |  |  |  |
| open_llm_leaderboard_v2 | maldv/Qwentile2.5-32B-Instruct | maldv/Qwentile2.5-32B-Instruct | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | maldv/Lytta2.5-32B-Instruct | maldv/Lytta2.5-32B-Instruct | hf_id | text-generation | 32.764 | apache-2.0 | 2025-01-02 |  |  |  |
| open_llm_leaderboard_v2 | meditsolutions/MSH-v1-Bielik-v2.3-Instruct-MedIT-merge | meditsolutions/MSH-v1-Bielik-v2.3-Instruct-MedIT-merge | hf_id | text-generation | 11.169 | apache-2.0 | 2024-10-29 |  |  |  |
| open_llm_leaderboard_v2 | m42-health/Llama3-Med42-70B | m42-health/Llama3-Med42-70B | hf_id | text-generation | 70.554 | llama3 | 2024-06-27 |  |  |  |
| open_llm_leaderboard_v2 | maldv/Awqward2.5-32B-Instruct | maldv/Awqward2.5-32B-Instruct | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-18 |  |  |  |
| open_llm_leaderboard_v2 | intervitens/mini-magnum-12b-v1.1 | intervitens/mini-magnum-12b-v1.1 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-07-24 |  |  |  |
| open_llm_leaderboard_v2 | invisietch/MiS-Firefly-v0.2-22B | invisietch/MiS-Firefly-v0.2-22B | hf_id | text-generation | 22.247 | other | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/MN-12b-RP-Ink | allura-org/MN-12b-RP-Ink | hf_id |  | 12.248 | apache-2.0 | 2024-12-25 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/MS-Meadowlark-22B | allura-org/MS-Meadowlark-22B | hf_id | text-generation | 22.247 | other | 2024-10-18 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/Mistral-Small-24b-Sertraline-0304 | allura-org/Mistral-Small-24b-Sertraline-0304 | hf_id | text-generation | 23.572 | apache-2.0 | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/Mistral-Small-Sisyphus-24b-2503 | allura-org/Mistral-Small-Sisyphus-24b-2503 | hf_id |  | 23.572 | apache-2.0 | 2025-03-03 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/TQ2.5-14B-Aletheia-v1 | allura-org/TQ2.5-14B-Aletheia-v1 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | allura-org/TQ2.5-14B-Neon-v1 | allura-org/TQ2.5-14B-Neon-v1 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | alpindale/WizardLM-2-8x22B | alpindale/WizardLM-2-8x22B | hf_id | text-generation | 140.621 | apache-2.0 | 2024-04-16 |  |  |  |
| open_llm_leaderboard_v2 | alpindale/magnum-72b-v1 | anthracite-org/magnum-v1-72b | hf_id | text-generation | 72.706 | other | 2024-06-17 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v1-72b | anthracite-org/magnum-v1-72b | hf_id | text-generation | 72.706 | other | 2024-06-17 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v2-12b | anthracite-org/magnum-v2-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-03 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v2-72b | anthracite-org/magnum-v2-72b | hf_id | text-generation | 72.706 | other | 2024-08-18 |  |  |  |
| open_llm_leaderboard_v2 | ZeusLabs/L3-Aethora-15B-V2 | SteelStorage/L3-Aethora-15B-V2 | hf_id | text-generation | 15.01 | cc-by-sa-4.0 | 2024-06-27 |  |  |  |
| open_llm_leaderboard_v2 | aaditya/Llama3-OpenBioLLM-70B | aaditya/Llama3-OpenBioLLM-70B | hf_id | text-generation | 70.0 | llama3 | 2024-04-24 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v3-27b-kto | anthracite-org/magnum-v3-27b-kto | hf_id | text-generation | 27.227 | gemma | 2024-09-06 |  |  |  |
| open_llm_leaderboard_v2 | aixonlab/Zara-14b-v1.2 | aixonlab/Zara-14b-v1.2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | byroneverson/Mistral-Small-Instruct-2409-abliterated | byroneverson/Mistral-Small-Instruct-2409-abliterated | hf_id | text-generation | 22.247 | other | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | cloudyu/Mixtral_34Bx2_MoE_60B | cloudyu/Mixtral_34Bx2_MoE_60B | hf_id | text-generation | 60.814 | apache-2.0 | 2024-01-05 |  |  |  |
| open_llm_leaderboard_v2 | cloudyu/Mixtral_7Bx2_MoE | cloudyu/Mixtral_7Bx2_MoE | hf_id | text-generation | 12.879 | cc-by-nc-4.0 | 2023-12-22 |  |  |  |
| open_llm_leaderboard_v2 | cloudyu/Yi-34Bx2-MoE-60B-DPO | cloudyu/Yi-34Bx2-MoE-60B-DPO | hf_id | text-generation | 60.814 | apache-2.0 | 2024-01-23 |  |  |  |
| open_llm_leaderboard_v2 | dfurman/CalmeRys-78B-Orpo-v0.1 | dfurman/CalmeRys-78B-Orpo-v0.1 | hf_id | text-generation | 77.965 | mit | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | dfurman/Qwen2-72B-Orpo-v0.1 | dfurman/Qwen2-72B-Orpo-v0.1 | hf_id | text-generation | 72.699 | other | 2024-07-05 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Medium | dnhkng/RYS-Medium | hf_id | text-generation | 18.731 | mit | 2024-07-17 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Llama-3-Huge-Instruct | dnhkng/RYS-Llama-3-Huge-Instruct | hf_id |  | 99.646 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Llama-3-Large-Instruct | dnhkng/RYS-Llama-3-Large-Instruct | hf_id |  | 73.976 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Llama3.1-Large | dnhkng/RYS-Llama3.1-Large | hf_id |  | 81.677 | mit | 2024-08-11 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-Phi-3-medium-4k-instruct | dnhkng/RYS-Phi-3-medium-4k-instruct | hf_id |  | 17.709 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-XLarge | dnhkng/RYS-XLarge | hf_id | text-generation | 77.965 | mit | 2024-07-24 |  |  |  |
| open_llm_leaderboard_v2 | dnhkng/RYS-XLarge-base | dnhkng/RYS-XLarge-base | hf_id |  | 77.972 | mit | 2024-08-02 |  |  |  |
| open_llm_leaderboard_v2 | davidkim205/nox-solar-10.7b-v4 | davidkim205/nox-solar-10.7b-v4 | hf_id | text-generation | 10.732 | apache-2.0 | 2024-03-16 |  |  |  |
| open_llm_leaderboard_v2 | cyberagent/calm3-22b-chat | cyberagent/calm3-22b-chat | hf_id | text-generation | 22.543 | apache-2.0 | 2024-07-01 |  |  |  |
| open_llm_leaderboard_v2 | davidkim205/Rhea-72b-v0.5 | davidkim205/Rhea-72b-v0.5 | hf_id | text-generation | 72.289 | apache-2.0 | 2024-03-22 |  |  |  |
| open_llm_leaderboard_v2 | avemio/GRAG-NEMO-12B-ORPO-HESSIAN-AI | avemio/German-RAG-NEMO-12B-ORPO-HESSIAN-AI | hf_id | question-answering | 12.248 | apache-2.0 | 2024-12-04 |  |  |  |
| open_llm_leaderboard_v2 | axolotl-ai-co/romulus-mistral-nemo-12b-simpo | axolotl-ai-co/romulus-mistral-nemo-12b-simpo | hf_id | text-generation | 12.248 | apache-2.0 | 2024-07-24 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B | bamec66557/MISCHIEVOUS-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.1v | bamec66557/MISCHIEVOUS-12B-Mix_0.1v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.2v | bamec66557/MISCHIEVOUS-12B-Mix_0.2v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.3v | bamec66557/MISCHIEVOUS-12B-Mix_0.3v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-15 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.4v | bamec66557/MISCHIEVOUS-12B-Mix_0.4v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-16 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Arcee-Nova | arcee-ai/Arcee-Nova | hf_id | text-generation | 72.706 | other | 2024-07-16 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v3-34b | anthracite-org/magnum-v3-34b | hf_id | text-generation | 34.389 | apache-2.0 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v4-12b | anthracite-org/magnum-v4-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-20 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v4-22b | anthracite-org/magnum-v4-22b | hf_id | text-generation | 22.247 | other | 2024-10-20 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v4-27b | anthracite-org/magnum-v4-27b | hf_id | text-generation | 27.227 | gemma | 2024-10-20 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.5v | bamec66557/MISCHIEVOUS-12B-Mix_0.5v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-16 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/SuperNova-Medius | arcee-ai/SuperNova-Medius | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-02 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Virtuoso-Lite | arcee-ai/Virtuoso-Lite | hf_id | text-generation | 10.306 | other | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Virtuoso-Small | arcee-ai/Virtuoso-Small | hf_id |  | 14.77 | apache-2.0 | 2024-12-01 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Virtuoso-Small-v2 | arcee-ai/Virtuoso-Small-v2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | bosonai/Higgs-Llama-3-70B | bosonai/Higgs-Llama-3-70B | hf_id | text-generation | 70.554 | other | 2024-06-05 |  |  |  |
| open_llm_leaderboard_v2 | braindao/DeepSeek-R1-Distill-Qwen-14B-ABUB-ST | braindao/DeepSeek-R1-Distill-Qwen-14B-ABUB-ST | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-12 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/VICIOUS_MESH-12B-GAMMA | bamec66557/VICIOUS_MESH-12B-GAMMA | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_0.6v | bamec66557/MISCHIEVOUS-12B-Mix_0.6v | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_III_IV_V | bamec66557/MISCHIEVOUS-12B-Mix_III_IV_V | hf_id | text-generation | 12.248 | mit | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_III_ex_V | bamec66557/MISCHIEVOUS-12B-Mix_III_ex_V | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-17 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/MISCHIEVOUS-12B-Mix_Neo | bamec66557/MISCHIEVOUS-12B-Mix_Neo | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/Mistral-Nemo-VICIOUS_MESH-12B-2407 | bamec66557/Mistral-Nemo-VICIOUS_MESH-12B-2407 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/NameLess-12B-prob | bamec66557/NameLess-12B-prob | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-25 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/VICIOUS_MESH-12B-ALPHA | bamec66557/VICIOUS_MESH-12B-ALPHA | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/VICIOUS_MESH-12B-BETA | bamec66557/VICIOUS_MESH-12B-BETA | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/VICIOUS_MESH-12B-NEMO | bamec66557/VICIOUS_MESH-12B-NEMO | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-21 |  |  |  |
| open_llm_leaderboard_v2 | bamec66557/VICIOUS_MESH-12B-OMEGA | bamec66557/VICIOUS_MESH-12B-OMEGA | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Qwenvergence-14B-v13-Prose-DS | sometimesanotion/Qwenvergence-14B-v13-Prose-DS | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Lamarck-14B-v0.3 | sometimesanotion/Lamarck-14B-v0.3 | hf_id | text-generation | 14.766 | apache-2.0 | 2024-12-06 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Lamarck-14B-v0.6 | sometimesanotion/Lamarck-14B-v0.6 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Lamarck-14B-v0.7-Fusion | sometimesanotion/Lamarck-14B-v0.7-Fusion | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Lamarck-14B-v0.7-rc4 | sometimesanotion/Lamarck-14B-v0.7 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Qwen2.5-14B-Vimarckoso-v3 | sometimesanotion/Qwen2.5-14B-Vimarckoso-v3 | hf_id | text-generation | 14.766 | apache-2.0 | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | sometimesanotion/Qwenvergence-14B-v6-Prose | sometimesanotion/Qwenvergence-14B-v6-Prose | hf_id | text-generation | 14.766 | apache-2.0 | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | sam-paech/Darkest-muse-v1 | sam-paech/Darkest-muse-v1 | hf_id |  | 10.159 | apache-2.0 | 2024-10-22 |  |  |  |
| open_llm_leaderboard_v2 | shivam9980/NEPALI-LLM | shivam9980/NEPALI-LLM | hf_id | text-generation | 10.273 | apache-2.0 | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-sft-0314-stage1-ckpt50 | sthenno/tempesthenno-sft-0314-stage1-ckpt50 | hf_id |  | 14.766 | apache-2.0 | 2025-03-13 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempestissimo-14b-0309 | sthenno/tempesthenno-ms-0309-001 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | sthenno-com/miscii-14b-0130 | sthenno/tempesthenno-icy-0130 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | sthenno-com/miscii-14b-0218 | sthenno-com/miscii-14b-0218 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-19 |  |  |  |
| open_llm_leaderboard_v2 | sthenno-com/miscii-14b-1028 | sthenno-com/miscii-14b-1028 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | sthenno-com/miscii-14b-1225 | sthenno-com/miscii-14b-1225 | hf_id | text-generation | 14.766 | apache-2.0 | 2024-12-24 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-sft-0309-ckpt10 | sthenno/tempesthenno-sft-0309-ckpt10 | hf_id |  | 14.766 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Lamarckvergence-14B | suayptalha/Lamarckvergence-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Lix-14B-v0.1 | suayptalha/Lix-14B-v0.1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Luminis-phi-4 | suayptalha/Luminis-phi-4 | hf_id | text-generation | 14.66 | mit | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | spow12/ChatWaifu_12B_v2.0 | spow12/ChatWaifu_12B_v2.0 | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-10-10 |  |  |  |
| open_llm_leaderboard_v2 | spow12/ChatWaifu_22B_v2.0_preview | spow12/ChatWaifu_22B_v2.0_preview | hf_id | text-generation | 22.247 | cc-by-nc-4.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | spow12/ChatWaifu_v1.4 | spow12/ChatWaifu_v1.4 | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-09-03 |  |  |  |
| open_llm_leaderboard_v2 | spow12/ChatWaifu_v2.0_22B | spow12/ChatWaifu_v2.0_22B | hf_id | text-generation | 22.247 | cc-by-nc-4.0 | 2024-10-11 |  |  |  |
| open_llm_leaderboard_v2 | ssmits/Qwen2.5-95B-Instruct | ssmits/Qwen2.5-95B-Instruct | hf_id | text-generation | 94.648 | other | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-fusion-0309 | sthenno/tempesthenno-fusion-0309 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-kto-0205-ckpt80 | sthenno/tempesthenno-kto-0205-ckpt80 | hf_id |  | 14.766 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-nuslerp-001 | sthenno/tempesthenno-nuslerp-001 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-11 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-nuslerp-0124 | sthenno/tempesthenno-nuslerp-0124 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | sthenno/tempesthenno-ppo-ckpt40 | sthenno/tempesthenno-ppo-ckpt40 | hf_id |  | 14.766 | apache-2.0 | 2025-01-16 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Volans-Opus-14B-Exp | prithivMLmods/Volans-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-11 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Sm5 | prithivMLmods/Sombrero-Opus-14B-Sm5 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Tadpole-Opus-14B-Exp | prithivMLmods/Tadpole-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-25 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Triangulum-v2-10B | prithivMLmods/Triangulum-v2-10B | hf_id | text-generation | 10.306 | llama3.1 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Tucana-Opus-14B-r999 | prithivMLmods/Tucana-Opus-14B-r999 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-28 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-v0.1 | prithivMLmods/Viper-Coder-v0.1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-v1.1 | prithivMLmods/Viper-Coder-v1.1 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-13 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-v1.6-r999 | prithivMLmods/Viper-Coder-v1.6-r999 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-v1.7-Vsm6 | prithivMLmods/Viper-Coder-v1.7-Vsm6 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-OneCoder-UIGEN | prithivMLmods/Viper-OneCoder-UIGEN | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Sm4 | prithivMLmods/Sombrero-Opus-14B-Sm4 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | qingy2019/Qwen2.5-Math-14B-Instruct | qingy2024/Qwen2.5-Math-14B-Instruct-Preview | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-01 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Porpoise-Opus-14B-Exp | prithivMLmods/Porpoise-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Lacerta-Opus-14B-Elite8 | prithivMLmods/Lacerta-Opus-14B-Elite8 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-27 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/LwQ-10B-Instruct | prithivMLmods/LwQ-10B-Instruct | hf_id | text-generation | 10.732 | llama3.1 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/LwQ-Reasoner-10B | prithivMLmods/LwQ-Reasoner-10B | hf_id | text-generation | 10.306 | llama3.1 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Corpus-14B-Exp.v2 | prithivMLmods/Megatron-Corpus-14B-Exp.v2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Opus-14B-Exp | prithivMLmods/Megatron-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-03 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Messier-Opus-14B-Elite7 | prithivMLmods/Messier-Opus-14B-Elite7 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Pegasus-Opus-14B-Exp | prithivMLmods/Pegasus-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Primal-Opus-14B-Optimus-v2 | prithivMLmods/Primal-Opus-14B-Optimus-v2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-27 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/QwQ-LCoT-14B-Conversational | prithivMLmods/QwQ-LCoT-14B-Conversational | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-18 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Elite6 | prithivMLmods/Sombrero-Opus-14B-Elite6 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-22 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Sm1 | prithivMLmods/Sombrero-Opus-14B-Sm1 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Sm2 | prithivMLmods/Sombrero-Opus-14B-Sm2 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | rootxhacker/Apollo_v2-32B | rootxhacker/Apollo_v2-32B | hf_id | text-generation | 32.764 | mit | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-32b | rombodawg/Rombos-LLM-V2.5-Qwen-32b | hf_id | text-generation | 32.764 | apache-2.0 | 2024-09-30 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-72b | rombodawg/Rombos-LLM-V2.5-Qwen-72b | hf_id | text-generation | 72.706 | other | 2024-09-30 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.6-Nemotron-70b | rombodawg/Rombos-LLM-V2.6-Nemotron-70b | hf_id |  | 70.554 | llama3.1 | 2024-10-17 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.6-Qwen-14b | rombodawg/Rombos-LLM-V2.6-Qwen-14b | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-12 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-LLM-V2.5-Qwen-14b | rombodawg/Rombos-LLM-V2.5-Qwen-14b | hf_id |  | 14.0 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | rubenroy/Geneva-12B-GCv2-5m | rubenroy/Geneva-12B-GCv2-5m | hf_id | text-generation | 12.248 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | rubenroy/Zurich-14B-GCv2-5m | rubenroy/Zurich-14B-GCv2-5m | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-31 |  |  |  |
| open_llm_leaderboard_v2 | redrix/AngelSlayer-12B-Unslop-Mell-RPMax-DARKNESS | redrix/AngelSlayer-12B-Unslop-Mell-RPMax-DARKNESS | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-05 |  |  |  |
| open_llm_leaderboard_v2 | raphgg/test-2.5-72B | raphgg/test-2.5-72B | hf_id | text-generation | 72.706 | apache-2.0 | 2023-07-27 |  |  |  |
| open_llm_leaderboard_v2 | recoilme/Gemma-2-Ataraxy-Gemmasutra-9B-slerp | recoilme/Gemma-2-Ataraxy-Gemmasutra-9B-slerp | hf_id | text-generation | 10.159 | apache-2.0 | 2024-09-11 |  |  |  |
| open_llm_leaderboard_v2 | recoilme/recoilme-gemma-2-9B-v0.2 | recoilme/recoilme-gemma-2-9B-v0.2 | hf_id |  | 10.159 | cc-by-nc-4.0 | 2024-09-18 |  |  |  |
| open_llm_leaderboard_v2 | recoilme/recoilme-gemma-2-9B-v0.3 | recoilme/recoilme-gemma-2-9B-v0.3 | hf_id |  | 10.159 | cc-by-nc-4.0 | 2024-09-18 |  |  |  |
| open_llm_leaderboard_v2 | recoilme/recoilme-gemma-2-9B-v0.4 | recoilme/recoilme-gemma-2-9B-v0.4 | hf_id |  | 10.159 | cc-by-nc-4.0 | 2024-09-18 |  |  |  |
| open_llm_leaderboard_v2 | redrix/patricide-12B-Unslop-Mell | redrix/patricide-12B-Unslop-Mell | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-01 |  |  |  |
| open_llm_leaderboard_v2 | rombodawg/Rombos-Coder-V2.5-Qwen-14b | rombodawg/Rombos-Coder-V2.5-Qwen-14b | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | win10/llama3-13.45b-Instruct | win10/llama3-13.45b-Instruct | hf_id | text-generation | 13.265 | llama3 | 2024-06-09 |  |  |  |
| open_llm_leaderboard_v2 | win10/miscii-14b-1M-0128 | win10/miscii-14b-1M-0128 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | xxx777xxxASD/L3.1-ClaudeMaid-4x8B | xxx777xxxASD/L3.1-ClaudeMaid-4x8B | hf_id | text-generation | 24.942 | llama3.1 | 2024-07-27 |  |  |  |
| open_llm_leaderboard_v2 | win10/Breeze-13B-32k-Instruct-v1_0 | win10/Breeze-13B-32k-Instruct-v1_0 | hf_id | text-generation | 12.726 | apache-2.0 | 2024-06-26 |  |  |  |
| open_llm_leaderboard_v2 | ycros/BagelMIsteryTour-v2-8x7B | ycros/BagelMIsteryTour-v2-8x7B | hf_id | text-generation | 46.703 | cc-by-nc-4.0 | 2024-01-19 |  |  |  |
| open_llm_leaderboard_v2 | unsloth/phi-4-bnb-4bit | unsloth/phi-4-bnb-4bit | hf_id | text-generation | 15.086 | mit | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | unsloth/phi-4-unsloth-bnb-4bit | unsloth/phi-4-unsloth-bnb-4bit | hf_id | text-generation | 15.059 | mit | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | uukuguy/speechless-codellama-34b-v2.0 | uukuguy/speechless-codellama-34b-v2.0 | hf_id | text-generation | 34.0 | llama2 | 2023-10-04 |  |  |  |
| open_llm_leaderboard_v2 | v000000/Qwen2.5-14B-Gutenberg-1e-Delta | v000000/Qwen2.5-14B-Gutenberg-1e-Delta | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | v000000/Qwen2.5-14B-Gutenberg-Instruct-Slerpeno | v000000/Qwen2.5-14B-Gutenberg-Instruct-Slerpeno | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | v000000/Qwen2.5-Lumen-14B | v000000/Qwen2.5-Lumen-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/Merge-Mixtral-Prometheus-8x7B | vicgalle/Merge-Mixtral-Prometheus-8x7B | hf_id | text-generation | 46.703 | apache-2.0 | 2024-05-04 |  |  |  |
| open_llm_leaderboard_v2 | Aryanne/QwentileSwap | Aryanne/QwentileSwap | hf_id | text-generation | 32.764 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | Azure99/Blossom-V6-14B | Azure99/Blossom-V6-14B | hf_id |  | 14.77 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | Azure99/blossom-v5-32b | Azure99/blossom-v5-32b | hf_id | text-generation | 32.512 | apache-2.0 | 2024-04-29 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/Rv0.4MT4g2-gemma-2-9B | zelk12/Rv0.4MT4g2-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | zetasepic/Qwen2.5-32B-Instruct-abliterated-v2 | zetasepic/Qwen2.5-32B-Instruct-abliterated-v2 | hf_id | text-generation | 32.764 | apache-2.0 | 2024-10-11 |  |  |  |
| open_llm_leaderboard_v2 | zetasepic/Qwen2.5-72B-Instruct-abliterated | zetasepic/Qwen2.5-72B-Instruct-abliterated | hf_id | text-generation | 72.706 | other | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | zhengr/MixTAO-7Bx2-MoE-v8.1 | mixtao/MixTAO-7Bx2-MoE-v8.1 | hf_id | text-generation | 12.879 | apache-2.0 | 2024-02-26 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT3-Gen4-gemma-2-9B | zelk12/MT3-Gen4-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-16 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT5-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT5-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | ArliAI/ArliAI-RPMax-12B-v1.1 | ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.1 | hf_id |  | 12.248 | apache-2.0 | 2024-08-31 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/phi-4-tensopolis-v1 | tensopolis/phi-4-tensopolis-v1 | hf_id |  | 14.66 | mit | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/qwen2.5-14b-tensopolis-v1 | tensopolis/qwen2.5-14b-tensopolis-v1 | hf_id |  | 14.77 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/virtuoso-lite-tensopolis-v1 | tensopolis/virtuoso-lite-tensopolis-v1 | hf_id |  | 10.306 | other | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/virtuoso-lite-tensopolis-v2 | tensopolis/virtuoso-lite-tensopolis-v2 | hf_id |  | 10.306 | other | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/virtuoso-small-tensopolis-v1 | tensopolis/virtuoso-small-tensopolis-v1 | hf_id |  | 14.77 | apache-2.0 | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/virtuoso-small-tensopolis-v2 | tensopolis/virtuoso-small-tensopolis-v2 | hf_id |  | 14.77 | apache-2.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/virtuoso-small-v2-tensopolis-v1 | tensopolis/virtuoso-small-v2-tensopolis-v1 | hf_id |  | 14.766 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/mistral-small-r1-tensopolis | tensopolis/mistral-small-r1-tensopolis | hf_id | text-generation | 23.572 | apache-2.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | tenyx/Llama3-TenyxChat-70B | tenyx/Llama3-TenyxChat-70B | hf_id | text-generation | 70.554 | llama3 | 2024-04-26 |  |  |  |
| open_llm_leaderboard_v2 | theprint/CleverBoi-Nemo-12B-v2 | theprint/CleverBoi-Nemo-12B-v2 | hf_id | text-generation | 12.0 | apache-2.0 | 2024-09-16 |  |  |  |
| open_llm_leaderboard_v2 | tanliboy/lambda-qwen2.5-14b-dpo-test | tanliboy/lambda-qwen2.5-14b-dpo-test | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | tanliboy/lambda-qwen2.5-32b-dpo-test | tanliboy/lambda-qwen2.5-32b-dpo-test | hf_id | text-generation | 32.764 | apache-2.0 | 2024-09-22 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/falcon3-10b-tensopolis-v1 | tensopolis/falcon3-10b-tensopolis-v1 | hf_id |  | 10.306 | other | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/falcon3-10b-tensopolis-v2 | tensopolis/falcon3-10b-tensopolis-v2 | hf_id |  | 10.306 | other | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/lamarckvergence-14b-tensopolis-v1 | tensopolis/lamarckvergence-14b-tensopolis-v1 | hf_id |  | 14.766 | apache-2.0 | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | tensopolis/mistral-small-2501-tensopolis-v1 | tensopolis/mistral-small-2501-tensopolis-v1 | hf_id |  | 23.572 | apache-2.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | tomasmcm/sky-t1-coder-32b-flash | tomasmcm/sky-t1-coder-32b-flash | hf_id | text-generation | 32.764 | apache-2.0 | 2025-02-22 |  |  |  |
| open_llm_leaderboard_v2 | theprint/ReWiz-Qwen-2.5-14B | theprint/ReWiz-Qwen-2.5-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-05 |  |  |  |
| open_llm_leaderboard_v2 | theprint/WorldBuilder-12B | theprint/WorldBuilder-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-27 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Jolt-v0.1 | prithivMLmods/Jolt-v0.1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Prism-12B-v2 | nbeerbower/Mistral-Nemo-Prism-12B-v2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Lyra-Gutenberg-mistral-nemo-12B | nbeerbower/Lyra-Gutenberg-mistral-nemo-12B | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-08-23 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Lyra4-Gutenberg-12B | nbeerbower/Lyra4-Gutenberg-12B | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-09-09 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Lyra4-Gutenberg2-12B | nbeerbower/Lyra4-Gutenberg2-12B | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-09-29 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mahou-1.5-mistral-nemo-12B-lorablated | nbeerbower/Mahou-1.5-mistral-nemo-12B-lorablated | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-19 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B | nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-26 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2 | nbeerbower/Mistral-Nemo-Gutenberg-Doppel-12B-v2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-04 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Moderne-12B-FFT-experimental | nbeerbower/Mistral-Nemo-Moderne-12B-FFT-experimental | hf_id | text-generation | 12.248 | apache-2.0 | 2024-11-19 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Prism-12B | nbeerbower/Mistral-Nemo-Prism-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Llama3.1-Gutenberg-Doppel-70B | nbeerbower/Llama3.1-Gutenberg-Doppel-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-11 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Nemo-Prism-12B-v7 | nbeerbower/Mistral-Nemo-Prism-12B-v7 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-11-13 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Small-Drummer-22B | nbeerbower/Mistral-Small-Drummer-22B | hf_id | text-generation | 22.247 | other | 2024-09-26 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Mistral-Small-Gutenberg-Doppel-22B | nbeerbower/Mistral-Small-Gutenberg-Doppel-22B | hf_id | text-generation | 22.247 | other | 2024-09-25 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Qwen2.5-Gutenberg-Doppel-14B | nbeerbower/Qwen2.5-Gutenberg-Doppel-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-11 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/SmolNemo-12B-FFT-experimental | nbeerbower/SmolNemo-12B-FFT-experimental | hf_id | text-generation | 12.248 | apache-2.0 | 2024-11-25 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/gemma2-gutenberg-27B | nbeerbower/gemma2-gutenberg-27B | hf_id | text-generation | 27.227 | gemma | 2024-09-09 |  |  |  |
| open_llm_leaderboard_v2 | natong19/Mistral-Nemo-Instruct-2407-abliterated | natong19/Mistral-Nemo-Instruct-2407-abliterated | hf_id |  | 12.248 | apache-2.0 | 2024-08-15 |  |  |  |
| open_llm_leaderboard_v2 | nazimali/Mistral-Nemo-Kurdish | nazimali/Mistral-Nemo-Kurdish | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-09 |  |  |  |
| open_llm_leaderboard_v2 | nazimali/Mistral-Nemo-Kurdish-Instruct | nazimali/Mistral-Nemo-Kurdish-Instruct | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-09 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/DoppelKartoffel-Mistral-Nemo-23B | nbeerbower/DoppelKartoffel-Mistral-Nemo-23B | hf_id | text-generation | 23.153 | apache-2.0 | 2025-02-15 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Dumpling-Qwen2.5-14B | nbeerbower/Dumpling-Qwen2.5-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-14 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/EVA-abliterated-TIES-Qwen2.5-14B | nbeerbower/EVA-abliterated-TIES-Qwen2.5-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Flammades-Mistral-Nemo-12B | flammenai/Flammades-Mistral-Nemo-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-05 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Kartoffel-Deepfry-12B | nbeerbower/Kartoffel-Deepfry-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/Llama-3.1-Nemotron-lorablated-70B | nbeerbower/Llama-3.1-Nemotron-lorablated-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-17 |  |  |  |
| open_llm_leaderboard_v2 | nhyha/N3N_Delirium-v1_1030_0227 | nhyha/N3N_Delirium-v1_1030_0227 | hf_id | text-generation | 10.159 | apache-2.0 | 2024-10-30 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/loki-v0.1-virtuoso | neopolita/loki-v0.1-virtuoso | hf_id |  | 14.77 | apache-2.0 | 2025-01-22 |  |  |  |
| open_llm_leaderboard_v2 | netease-youdao/Confucius-o1-14B | netease-youdao/Confucius-o1-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-20 |  |  |  |
| open_llm_leaderboard_v2 | newsbang/Homer-v1.0-Qwen2.5-72B | newsbang/Homer-v1.0-Qwen2.5-72B | hf_id |  | 72.706 | apache-2.0 | 2024-12-16 |  |  |  |
| open_llm_leaderboard_v2 | nhyha/N3N_gemma-2-9b-it_20241029_1532 | nhyha/N3N_gemma-2-9b-it_20241029_1532 | hf_id | text-generation | 10.159 | gemma | 2024-10-29 |  |  |  |
| open_llm_leaderboard_v2 | nhyha/N3N_gemma-2-9b-it_20241110_2026 | nhyha/N3N_gemma-2-9b-it_20241110_2026 | hf_id | text-generation | 10.159 | gemma | 2024-11-12 |  |  |  |
| open_llm_leaderboard_v2 | nisten/franqwenstein-35b | nisten/franqwenstein-35b | hf_id |  | 34.714 | mit | 2024-10-03 |  |  |  |
| open_llm_leaderboard_v2 | nisten/tqwendo-36b | nisten/tqwendo-36b | hf_id | text-generation | 35.69 | mit | 2024-12-21 |  |  |  |
| open_llm_leaderboard_v2 | nlpguy/Mistral-NeMo-Minitron-Upscale-v1 | nlpguy/Mistral-NeMo-Minitron-Upscale-v1 | hf_id | text-generation | 12.451 | other | 2024-09-29 |  |  |  |
| open_llm_leaderboard_v2 | nlpguy/Mistral-NeMo-Minitron-Upscale-v2 | nlpguy/Mistral-NeMo-Minitron-Upscale-v2 | hf_id | text-generation | 12.451 | other | 2024-09-29 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutenberg-12B-v4 | nbeerbower/mistral-nemo-gutenberg-12B-v4 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-22 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/llama3.1-kartoffeldes-70B | nbeerbower/llama3.1-kartoffeldes-70B | hf_id | text-generation | 70.554 | llama3.1 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-bophades-12B | nbeerbower/mistral-nemo-bophades-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-bophades3-12B | nbeerbower/mistral-nemo-bophades3-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-01-13 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-cc-12B | nbeerbower/mistral-nemo-cc-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-18 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutades-12B | nbeerbower/mistral-nemo-gutades-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutenberg-12B | nbeerbower/mistral-nemo-gutenberg-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutenberg-12B-v2 | nbeerbower/mistral-nemo-gutenberg-12B-v2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutenberg-12B-v3 | nbeerbower/mistral-nemo-gutenberg-12B-v3 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-15 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-gutenberg2-12B-test | nbeerbower/mistral-nemo-gutenberg2-12B-test | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-kartoffel-12B | nbeerbower/mistral-nemo-kartoffel-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-narwhal-12B | nbeerbower/mistral-nemo-narwhal-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2025-01-13 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/mistral-nemo-wissenschaft-12B | nbeerbower/mistral-nemo-wissenschaft-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | neopolita/jessi-v0.1-virtuoso-small | neopolita/jessi-v0.1-virtuoso-small | hf_id |  | 14.77 | apache-2.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Tess-3-Mistral-Nemo-12B | migtissera/Tess-3-Mistral-Nemo-12B | hf_id |  | 12.248 | apache-2.0 | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Tess-v2.5-Phi-3-medium-128k-14B | migtissera/Tess-v2.5-Phi-3-medium-128k-14B | hf_id | text-generation | 13.96 | mit | 2024-06-05 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Tess-v2.5.2-Qwen2-72B | migtissera/Tess-v2.5.2-Qwen2-72B | hf_id | text-generation | 72.0 | other | 2024-06-13 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Trinity-2-Codestral-22B | migtissera/Trinity-2-Codestral-22B | hf_id |  | 22.247 | other | 2024-08-07 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Trinity-2-Codestral-22B-v0.2 | migtissera/Trinity-2-Codestral-22B-v0.2 | hf_id |  | 22.247 | other | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | mistral-community/mixtral-8x22B-v0.3 | mistral-community/mixtral-8x22B-v0.3 | hf_id | text-generation | 140.63 | apache-2.0 | 2024-05-25 |  |  |  |
| open_llm_leaderboard_v2 | meraGPT/mera-mix-4x7B | meraGPT/mera-mix-4x7B | hf_id | text-generation | 24.154 | apache-2.0 | 2024-04-13 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Codestral-22B-v0.1 | mistralai/Codestral-22B-v0.1 | hf_id |  | 22.247 | other | 2024-05-29 |  |  |  |
| open_llm_leaderboard_v2 | microsoft/Orca-2-13b | microsoft/Orca-2-13b | hf_id | text-generation | 13.0 | other | 2023-11-14 |  |  |  |
| open_llm_leaderboard_v2 | microsoft/Phi-3-medium-128k-instruct | microsoft/Phi-3-medium-128k-instruct | hf_id | text-generation | 13.96 | mit | 2024-05-07 |  |  |  |
| open_llm_leaderboard_v2 | mlabonne/BigQwen2.5-Echo-47B-Instruct | mlabonne/BigQwen2.5-Echo-47B-Instruct | hf_id | text-generation | 47.392 | apache-2.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | mlabonne/Hermes-3-Llama-3.1-70B-lorablated | mlabonne/Hermes-3-Llama-3.1-70B-lorablated | hf_id | text-generation | 70.554 |  | 2024-08-16 |  |  |  |
| open_llm_leaderboard_v2 | mlx-community/Mistral-Small-24B-Instruct-2501-bf16 | mlx-community/Mistral-Small-24B-Instruct-2501-bf16 | hf_id |  | 23.572 | apache-2.0 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | mmnga/Llama-3-70B-japanese-suzume-vector-v0.1 | mmnga/Llama-3-70B-japanese-suzume-vector-v0.1 | hf_id | text-generation | 70.554 | llama3 | 2024-04-28 |  |  |  |
| open_llm_leaderboard_v2 | mlabonne/BigQwen2.5-52B-Instruct | mlabonne/BigQwen2.5-52B-Instruct | hf_id | text-generation | 52.268 | apache-2.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | moeru-ai/L3.1-Moe-2x8B-v0.2 | moeru-ai/L3.1-Moe-2x8B-v0.2 | hf_id | text-generation | 13.668 | llama3.1 | 2024-10-25 |  |  |  |
| open_llm_leaderboard_v2 | moeru-ai/L3.1-Moe-4x8B-v0.1 | moeru-ai/L3.1-Moe-4x8B-v0.1 | hf_id | text-generation | 24.942 | llama3.1 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | moeru-ai/L3.1-Moe-4x8B-v0.2 | moeru-ai/L3.1-Moe-4x8B-v0.2 | hf_id | text-generation | 24.942 | llama3.1 | 2024-10-30 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-Small-24B-Base-2501 | mistralai/Mistral-Small-24B-Base-2501 | hf_id |  | 23.572 | apache-2.0 | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-Nemo-Base-2407 | mistralai/Mistral-Nemo-Base-2407 | hf_id |  | 12.248 | apache-2.0 | 2024-07-18 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-Nemo-Instruct-2407 | mistralai/Mistral-Nemo-Instruct-2407 | hf_id |  | 12.248 | apache-2.0 | 2024-07-17 |  |  |  |
| open_llm_leaderboard_v2 | nlpguy/Mistral-NeMo-Minitron-Upscale-v3 | nlpguy/Mistral-NeMo-Minitron-Upscale-v3 | hf_id | text-generation | 12.451 | other | 2024-10-04 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-Small-Instruct-2409 | mistralai/Mistral-Small-Instruct-2409 | hf_id |  | 22.247 | other | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mixtral-8x22B-Instruct-v0.1 | mistralai/Mixtral-8x22B-Instruct-v0.1 | hf_id |  | 140.63 | apache-2.0 | 2024-04-16 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mixtral-8x22B-v0.1 | mistralai/Mixtral-8x22B-v0.1 | hf_id |  | 140.621 | apache-2.0 | 2024-04-16 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mixtral-8x7B-Instruct-v0.1 | mistralai/Mixtral-8x7B-Instruct-v0.1 | hf_id |  | 46.703 | apache-2.0 | 2023-12-10 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mixtral-8x7B-v0.1 | mistralai/Mixtral-8x7B-v0.1 | hf_id |  | 46.703 | apache-2.0 | 2023-12-01 |  |  |  |
| open_llm_leaderboard_v2 | mixtao/MixTAO-7Bx2-MoE-v8.1 | mixtao/MixTAO-7Bx2-MoE-v8.1 | hf_id | text-generation | 12.879 | apache-2.0 | 2024-02-26 |  |  |  |
| open_llm_leaderboard_v2 | mkurman/phi4-MedIT-10B-o1 | mkurman/phi4-MedIT-10B-o1 | hf_id | text-generation | 10.255 | mit | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Elita-1 | prithivMLmods/Elita-1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite2-R1 | prithivMLmods/Calcium-Opus-14B-Elite2-R1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite3 | prithivMLmods/Calcium-Opus-14B-Elite3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite4 | prithivMLmods/Calcium-Opus-14B-Elite4 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-20B-v1 | prithivMLmods/Calcium-Opus-20B-v1 | hf_id | text-generation | 19.173 | apache-2.0 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Coma-II-14B | prithivMLmods/Coma-II-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Condor-Opus-14B-Exp | prithivMLmods/Condor-Opus-14B-Exp | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Cygnus-II-14B | prithivMLmods/Cygnus-II-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Deepthink-Reasoning-14B | prithivMLmods/Deepthink-Reasoning-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-20 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Dinobot-Opus-14B-Exp | prithivMLmods/Dinobot-Opus-14B-Exp | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite2 | prithivMLmods/Calcium-Opus-14B-Elite2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Epimetheus-14B-Axo | prithivMLmods/Epimetheus-14B-Axo | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-03 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Equuleus-Opus-14B-Exp | prithivMLmods/Equuleus-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Eridanus-Opus-14B-r999 | prithivMLmods/Eridanus-Opus-14B-r999 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-28 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Evac-Opus-14B-Exp | prithivMLmods/Evac-Opus-14B-Exp | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Gaea-Opus-14B-Exp | prithivMLmods/Gaea-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-11 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Galactic-Qwen-14B-Exp1 | prithivMLmods/Galactic-Qwen-14B-Exp1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Galactic-Qwen-14B-Exp2 | prithivMLmods/Galactic-Qwen-14B-Exp2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Gauss-Opus-14B-R999 | prithivMLmods/Gauss-Opus-14B-R999 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-03 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Blaze-14B-xElite | prithivMLmods/Blaze-14B-xElite | hf_id | text-generation | 14.66 | llama3.1 | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite | prithivMLmods/Calcium-Opus-14B-Elite | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Calcium-Opus-14B-Elite-1M | prithivMLmods/Calcium-Opus-14B-Elite-1M | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | oxyapi/oxy-1-small | oxyapi/oxy-1-small | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-01 |  |  |  |
| open_llm_leaderboard_v2 | paloalma/ECE-TW3-JRGL-V2 | paloalma/ECE-TW3-JRGL-V2 | hf_id | text-generation | 72.288 | apache-2.0 | 2024-04-04 |  |  |  |
| open_llm_leaderboard_v2 | paloalma/ECE-TW3-JRGL-V5 | paloalma/ECE-TW3-JRGL-V5 | hf_id | text-generation | 72.289 | apache-2.0 | 2024-04-11 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/AceMath-72B-RM | nvidia/AceMath-72B-RM | hf_id | text-generation | 71.461 | cc-by-nc-4.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | nothingiisreal/MN-12B-Starcannon-v2 | nothingiisreal/MN-12B-Starcannon-v2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/AceInstruct-72B | nvidia/AceInstruct-72B | hf_id | text-generation | 72.706 | cc-by-nc-4.0 | 2025-01-15 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/AceMath-72B-Instruct | nvidia/AceMath-72B-Instruct | hf_id | text-generation | 72.706 | cc-by-nc-4.0 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | paloalma/Le_Triomphant-ECE-TW3 | paloalma/Le_Triomphant-ECE-TW3 | hf_id | text-generation | 72.289 | apache-2.0 | 2024-04-01 |  |  |  |
| open_llm_leaderboard_v2 | nvidia/Llama-3.1-Nemotron-70B-Instruct-HF | nvidia/Llama-3.1-Nemotron-70B-Instruct-HF | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-12 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_2_14B | pankajmathur/orca_mini_phi-4 | hf_id | text-generation | 14.66 | mit | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_2_70b | pankajmathur/orca_mini_v9_2_70b | hf_id | text-generation | 70.554 | llama3.3 | 2024-12-30 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v9_4_70B | pankajmathur/orca_mini_v9_4_70B | hf_id | text-generation | 70.554 | llama3.3 | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v8_1_70b | pankajmathur/orca_mini_v8_1_70b | hf_id | text-generation | 70.554 | llama3.3 | 2024-12-12 |  |  |  |
| open_llm_leaderboard_v2 | paulml/ECE-ILAB-Q1 | paulml/ECE-ILAB-Q1 | hf_id | text-generation | 72.706 | other | 2024-06-06 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v3_70b | pankajmathur/orca_mini_v3_70b | hf_id | text-generation | 68.977 | other | 2023-08-10 |  |  |  |
| open_llm_leaderboard_v2 | paloalma/TW3-JRGL-v2 | paloalma/TW3-JRGL-v2 | hf_id | text-generation | 72.289 | apache-2.0 | 2024-04-01 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/model_007_13b_v2 | pankajmathur/model_007_13b_v2 | hf_id | text-generation | 13.016 | llama2 | 2023-08-12 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_phi-4 | pankajmathur/orca_mini_phi-4 | hf_id | text-generation | 14.66 | mit | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v3_13b | pankajmathur/orca_mini_v3_13b | hf_id | text-generation | 13.016 | other | 2023-08-09 |  |  |  |
| open_llm_leaderboard_v2 | pankajmathur/orca_mini_v7_72b | pankajmathur/orca_mini_v7_72b | hf_id | text-generation | 72.706 | apache-2.0 | 2024-06-26 |  |  |  |
| open_llm_leaderboard_v2 | NikolaSigmoid/phi-4-14b | NikolaSigmoid/phi-4-14b | hf_id |  | 14.0 | apache-2.0 | 2025-02-26 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-FoxFrame2-test | DoppelReflEx/MN-12B-FoxFrame-Miyuri | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-FoxFrame3-test | DoppelReflEx/MN-12B-FoxFrame-Yukina | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Kakigori | DoppelReflEx/MN-12B-Kakigori | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | Nexusflow/NexusRaven-V2-13B | Nexusflow/NexusRaven-V2-13B | hf_id | text-generation | 13.016 | other | 2023-12-04 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/Yarn-Llama-2-13b-128k | NousResearch/Yarn-Llama-2-13b-128k | hf_id | text-generation | 13.0 |  | 2023-08-30 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/Nous-Hermes-2-SOLAR-10.7B | NousResearch/Nous-Hermes-2-SOLAR-10.7B | hf_id | text-generation | 10.732 | apache-2.0 | 2024-01-01 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/Nous-Hermes-2-Mixtral-8x7B-SFT | NousResearch/Nous-Hermes-2-Mixtral-8x7B-SFT | hf_id | text-generation | 46.703 | apache-2.0 | 2023-12-26 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/Nous-Hermes-2-Mixtral-8x7B-DPO | NousResearch/Nous-Hermes-2-Mixtral-8x7B-DPO | hf_id | text-generation | 46.703 | apache-2.0 | 2024-01-11 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/Hermes-3-Llama-3.1-70B | NousResearch/Hermes-3-Llama-3.1-70B | hf_id | text-generation | 70.554 | llama3 | 2024-07-29 |  |  |  |
| open_llm_leaderboard_v2 | NousResearch/DeepHermes-3-Mistral-24B-Preview | NousResearch/DeepHermes-3-Mistral-24B-Preview | hf_id | text-generation | 23.572 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | Nohobby/MS-Schisandra-22B-v0.2 | Nohobby/MS-Schisandra-22B-v0.2 | hf_id | text-generation | 22.247 | other | 2024-11-02 |  |  |  |
| open_llm_leaderboard_v2 | Nohobby/MS-Schisandra-22B-v0.1 | Nohobby/MS-Schisandra-22B-v0.1 | hf_id | text-generation | 22.247 | other | 2024-10-26 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Nera_Noctis-12B | ChaoticNeutrals/Nera_Noctis-12B | hf_id |  | 12.248 | other | 2025-01-01 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Captain_BMO-12B | Nitral-AI/Captain_BMO-12B | hf_id |  | 12.248 | other | 2024-11-01 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Captain-Eris_Violet-V0.420-12B | Nitral-AI/Captain-Eris_Violet-V0.420-12B | hf_id | text-generation | 12.248 | other | 2024-12-16 |  |  |  |
| open_llm_leaderboard_v2 | NLPark/Shi-Ci-Robin-Test_3AD80 | NLPark/Shi-Ci-Robin-Test_3AD80 | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-25 |  |  |  |
| open_llm_leaderboard_v2 | NLPark/B-and-W_Flycatcher-3AD1E | NLPark/B-and-W_Flycatcher-3AD1E | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-28 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MiniusLight-24B | DoppelReflEx/MiniusLight-24B | hf_id | text-generation | 23.572 | cc-by-nc-4.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MiniusLight-24B-v1c-test | DoppelReflEx/MiniusLight-24B-v1.01 | hf_id | text-generation | 23.572 | cc-by-nc-4.0 | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MiniusLight-24B-v1d-test | DoppelReflEx/MiniusLight-24B | hf_id | text-generation | 23.572 | cc-by-nc-4.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-WolFrame | DoppelReflEx/MN-12B-WolFrame | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | EVA-UNIT-01/EVA-Qwen2.5-14B-v0.2 | EVA-UNIT-01/EVA-Qwen2.5-14B-v0.2 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-06 |  |  |  |
| open_llm_leaderboard_v2 | EVA-UNIT-01/EVA-Qwen2.5-72B-v0.2 | EVA-UNIT-01/EVA-Qwen2.5-72B-v0.2 | hf_id | text-generation | 72.706 | other | 2024-11-21 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-LilithFrame-Experiment-4 | DoppelReflEx/MN-12B-WolFrame-Ver.B | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-30 |  |  |  |
| open_llm_leaderboard_v2 | NeverSleep/Lumimaid-v0.2-12B | NeverSleep/Lumimaid-v0.2-12B | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2024-07-25 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Mimicore-GreenSnake | DoppelReflEx/MN-12B-Mimicore-GreenSnake | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | Nekochu/Luminia-13B-v3 | Nekochu/Luminia-13B-v3 | hf_id | text-generation | 13.016 | apache-2.0 | 2024-03-18 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Mimicore-Nocturne | DoppelReflEx/MN-12B-Mimicore-Nocturne | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-03-08 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Mimicore-Orochi | DoppelReflEx/MN-12B-Mimicore-Orochi | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-28 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Mimicore-WhiteSnake | DoppelReflEx/MN-12B-Mimicore-WhiteSnake | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | DoppelReflEx/MN-12B-Mimicore-WhiteSnake-v2-Experiment-4 | DoppelReflEx/MN-12B-WolFrame | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-01-29 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/QwQ-32B-Preview | Qwen/QwQ-32B-Preview | hf_id | text-generation | 32.764 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/QwQ-32B | Qwen/QwQ-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2025-03-05 |  |  |  |
| open_llm_leaderboard_v2 | Quazim0t0/Phi4.Turn.R1Distill_v1.5.1-Tensors | Quazim0t0/Phi4.Turn.R1Distill_v1.5.1-Tensors | hf_id | text-generation | 14.66 | apache-2.0 | 2025-01-31 |  |  |  |
| open_llm_leaderboard_v2 | PrimeIntellect/INTELLECT-1-Instruct | PrimeIntellect/INTELLECT-1-Instruct | hf_id | text-generation | 10.211 | apache-2.0 | 2024-11-28 |  |  |  |
| open_llm_leaderboard_v2 | PrimeIntellect/INTELLECT-1 | PrimeIntellect/INTELLECT-1 | hf_id | text-generation | 10.211 | apache-2.0 | 2024-11-28 |  |  |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_10.7B_48Layers-Interleaved | Pretergeek/OpenChat-3.5-0106_10.7B_48Layers-Interleaved | hf_id | text-generation | 10.732 | apache-2.0 | 2024-08-10 |  |  |  |
| open_llm_leaderboard_v2 | Pretergeek/OpenChat-3.5-0106_10.7B_48Layers-Appended | Pretergeek/OpenChat-3.5-0106_10.7B_48Layers-Appended | hf_id | text-generation | 10.732 | apache-2.0 | 2024-07-27 |  |  |  |
| open_llm_leaderboard_v2 | PocketDoc/Dans-SakuraKaze-V1.0.0-12b | PocketDoc/Dans-SakuraKaze-V1.0.0-12b | hf_id |  | 12.248 | apache-2.0 | 2025-02-13 |  |  |  |
| open_llm_leaderboard_v2 | PocketDoc/Dans-PersonalityEngine-V1.2.0-24b | PocketDoc/Dans-PersonalityEngine-V1.2.0-24b | hf_id | text-generation | 23.572 | apache-2.0 | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | PocketDoc/Dans-PersonalityEngine-V1.1.0-12b | PocketDoc/Dans-PersonalityEngine-V1.1.0-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-12-19 |  |  |  |
| open_llm_leaderboard_v2 | Daemontatox/Llama3.3-70B-CogniLink | Daemontatox/Llama3.3-70B-CogniLink | hf_id | text-generation | 70.554 | apache-2.0 | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-57B-A14B-Instruct | Qwen/Qwen2-57B-A14B-Instruct | hf_id | text-generation | 57.409 | apache-2.0 | 2024-06-04 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-57B-A14B | Qwen/Qwen2-57B-A14B | hf_id | text-generation | 57.409 | apache-2.0 | 2024-05-22 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-MoE-A2.7B-Chat | Qwen/Qwen1.5-MoE-A2.7B-Chat | hf_id | text-generation | 14.316 | other | 2024-03-14 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-32B-Chat | Qwen/Qwen1.5-32B-Chat | hf_id | text-generation | 32.512 | other | 2024-04-03 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-32B | Qwen/Qwen1.5-32B | hf_id | text-generation | 32.512 | other | 2024-04-01 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-14B-Chat | Qwen/Qwen1.5-14B-Chat | hf_id | text-generation | 14.167 | other | 2024-01-30 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-14B | Qwen/Qwen1.5-14B | hf_id | text-generation | 14.167 | other | 2024-01-22 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-110B-Chat | Qwen/Qwen1.5-110B-Chat | hf_id | text-generation | 111.21 | other | 2024-04-25 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen1.5-110B | Qwen/Qwen1.5-110B | hf_id | text-generation | 111.21 | other | 2024-04-25 |  |  |  |
| open_llm_leaderboard_v2 | Dans-DiscountModels/Dans-Instruct-CoreCurriculum-12b-ChatML | Dans-DiscountModels/Dans-Instruct-CoreCurriculum-12b-ChatML | hf_id |  | 12.248 | apache-2.0 | 2024-09-04 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.1-70b-v22.1-131k | OpenBuddy/openbuddy-llama3.1-70b-v22.1-131k | hf_id | text-generation | 70.554 | other | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3-70b-v21.2-32k | OpenBuddy/openbuddy-llama3-70b-v21.2-32k | hf_id | text-generation | 70.554 | other | 2024-06-12 |  |  |  |
| open_llm_leaderboard_v2 | NyxKrage/Microsoft_Phi-4 | NyxKrage/Microsoft_Phi-4 | hf_id |  | 14.66 | other | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | NucleusAI/nucleus-22B-token-500B | NucleusAI/nucleus-22B-token-500B | hf_id | text-generation | 21.828 | mit | 2023-10-06 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-yi1.5-34b-v21.3-32k | OpenBuddy/openbuddy-yi1.5-34b-v21.3-32k | hf_id | text-generation | 34.407 | apache-2.0 | 2024-06-05 |  |  |  |
| open_llm_leaderboard_v2 | P0x0/Astra-v1-12B | P0x0/Astra-v1-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-21 |  |  |  |
| open_llm_leaderboard_v2 | Orion-zhen/phi-4-abliterated | Orion-zhen/phi-4-abliterated | hf_id | text-generation | 14.66 | gpl-3.0 | 2024-12-17 |  |  |  |
| open_llm_leaderboard_v2 | OpenGenerativeAI/Bifrost-14B | OpenGenerativeAI/Bifrost-14B | hf_id | text-generation | 14.66 | apache-2.0 | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | OpenGenerativeAI/Bifrost | OpenGenerativeAI/Bifrost | hf_id | text-generation | 14.66 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-zero-14b-v22.3-32k | OpenBuddy/openbuddy-zero-14b-v22.3-32k | hf_id | text-generation | 14.022 | other | 2024-07-16 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-qwq-32b-v24.2-200k | OpenBuddy/openbuddy-qwq-32b-v24.2-200k | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-qwq-32b-v24.1-200k | OpenBuddy/openbuddy-qwq-32b-v24.1-200k | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-21 |  |  |  |
| open_llm_leaderboard_v2 | Dans-DiscountModels/12b-mn-dans-reasoning-test-2 | Dans-DiscountModels/12b-mn-dans-reasoning-test-2 | hf_id |  | 12.248 |  | 2025-03-07 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-qwen2.5llamaify-14b-v23.3-200k | OpenBuddy/openbuddy-qwen2.5llamaify-14b-v23.3-200k | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-02 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-qwen2.5llamaify-14b-v23.1-200k | OpenBuddy/openbuddy-qwen2.5llamaify-14b-v23.1-200k | hf_id | text-generation | 14.77 | apache-2.0 | 2024-09-23 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-nemotron-70b-v23.1-131k | OpenBuddy/openbuddy-nemotron-70b-v23.1-131k | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-20 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-mixtral-7bx8-v18.1-32k | OpenBuddy/openbuddy-mixtral-7bx8-v18.1-32k | hf_id | text-generation | 46.741 | apache-2.0 | 2024-02-12 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-llama3.3-70b-v24.1-131k | OpenBuddy/openbuddy-llama3.3-70b-v24.1-131k | hf_id | text-generation | 70.554 | llama3.3 | 2024-12-08 |  |  |  |
| open_llm_leaderboard_v2 | Dans-DiscountModels/12b-mn-dans-reasoning-test-3 | Dans-DiscountModels/12b-mn-dans-reasoning-test-3 | hf_id |  | 12.248 |  | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Phi-3-medium-4k-inst-Philos | EpistemeAI2/Fireball-Phi-3-medium-4k-inst-Philos | hf_id | text-generation | 13.96 | apache-2.0 | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | Jacoby746/Proto-Athena-v0.2-4x7B | Jacoby746/Proto-Athena-v0.2-4x7B | hf_id |  | 24.154 | apache-2.0 | 2024-09-21 |  |  |  |
| open_llm_leaderboard_v2 | Krystalan/DRT-o1-14B | Krystalan/DRT-14B | hf_id | text-generation | 14.77 | cc-by-nc-sa-4.0 | 2024-12-23 |  |  |  |
| open_llm_leaderboard_v2 | Kquant03/CognitiveFusion2-4x7B-BF16 | Kquant03/CognitiveFusion2-4x7B-BF16 | hf_id | text-generation | 24.154 | apache-2.0 | 2024-04-06 |  |  |  |
| open_llm_leaderboard_v2 | JungZoona/T3Q-qwen2.5-14b-v1.0-e3 | JungZoona/T3Q-qwen2.5-14b-v1.0-e3 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | JungZoona/T3Q-Qwen2.5-14B-Instruct-1M-e3 | JungZoona/T3Q-qwen2.5-14b-v1.0-e3 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | HelpingAI/Cipher-20B | HelpingAI/Cipher-20B | hf_id | text-generation | 20.551 | other | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | Gryphe/Pantheon-RP-Pure-1.6.2-22b-Small | Gryphe/Pantheon-RP-Pure-1.6.2-22b-Small | hf_id |  | 22.247 | other | 2024-10-13 |  |  |  |
| open_llm_leaderboard_v2 | Gryphe/Pantheon-RP-1.6-12b-Nemo-KTO | Gryphe/Pantheon-RP-1.6-12b-Nemo-KTO | hf_id |  | 12.248 | apache-2.0 | 2024-08-28 |  |  |  |
| open_llm_leaderboard_v2 | Gryphe/Pantheon-RP-1.6-12b-Nemo | Gryphe/Pantheon-RP-1.6-12b-Nemo | hf_id |  | 12.248 | apache-2.0 | 2024-08-18 |  |  |  |
| open_llm_leaderboard_v2 | Gryphe/Pantheon-RP-1.5-12b-Nemo | Gryphe/Pantheon-RP-1.5-12b-Nemo | hf_id | text-generation | 12.248 | apache-2.0 | 2024-07-25 |  |  |  |
| open_llm_leaderboard_v2 | GritLM/GritLM-8x7B-KTO | GritLM/GritLM-8x7B-KTO | hf_id | text-generation | 46.703 | apache-2.0 | 2024-04-17 |  |  |  |
| open_llm_leaderboard_v2 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-14B-Instruct-abliterated-v4 | Goekdeniz-Guelmez/Josiefied-Qwen2.5-14B-Instruct-abliterated-v4 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-21 |  |  |  |
| open_llm_leaderboard_v2 | IntervitensInc/internlm2_5-20b-llamafied | IntervitensInc/internlm2_5-20b-llamafied | hf_id | text-generation | 19.861 | apache-2.0 | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | FINGU-AI/Ultimos-32B | FINGU-AI/Ultimos-32B | hf_id | text-generation | 17.649 | mit | 2025-02-10 |  |  |  |
| open_llm_leaderboard_v2 | FallenMerick/Chewy-Lemon-Cookie-11B | FallenMerick/Chewy-Lemon-Cookie-11B | hf_id | text-generation | 10.732 | cc-by-4.0 | 2024-06-06 |  |  |  |
| open_llm_leaderboard_v2 | HumanLLMs/Humanish-Mistral-Nemo-Instruct-2407 | HumanLLMs/Human-Like-Mistral-Nemo-Instruct-2407 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-06 |  |  |  |
| open_llm_leaderboard_v2 | GalrionSoftworks/MagnusIntellectus-12B-v1 | GalrionSoftworks/MagnusIntellectus-12B-v1 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-qwen2-72b | MaziyarPanahi/calme-2.2-qwen2-72b | hf_id | text-generation | 72.706 | other | 2024-07-09 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-llama3-70b | MaziyarPanahi/calme-2.2-llama3-70b | hf_id | text-generation | 70.554 | llama3 | 2024-04-27 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-rys-78b | MaziyarPanahi/calme-2.1-rys-78b | hf_id | text-generation | 77.965 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-qwen2.5-72b | MaziyarPanahi/calme-2.1-qwen2.5-72b | hf_id | text-generation | 72.7 | other | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.1-qwen2-72b | MaziyarPanahi/calme-2.1-qwen2-72b | hf_id | text-generation | 72.699 | other | 2024-06-08 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Qwen1.5-MoE-A2.7B-Wikihow | MaziyarPanahi/Qwen1.5-MoE-A2.7B-Wikihow | hf_id | text-generation | 14.316 | apache-2.0 | 2024-03-30 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-qwen2.5-72b | MaziyarPanahi/calme-2.2-qwen2.5-72b | hf_id | text-generation | 72.7 | other | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Llama-3-70B-Instruct-v0.1 | MaziyarPanahi/Llama-3-70B-Instruct-v0.1 | hf_id | text-generation | 70.554 | llama3 | 2024-05-14 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Calme-4x7B-MoE-v0.2 | MaziyarPanahi/Calme-4x7B-MoE-v0.2 | hf_id | text-generation | 24.154 | apache-2.0 | 2024-03-17 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/Calme-4x7B-MoE-v0.1 | MaziyarPanahi/Calme-4x7B-MoE-v0.1 | hf_id | text-generation | 24.154 | apache-2.0 | 2024-03-17 |  |  |  |
| open_llm_leaderboard_v2 | Epiculous/Azure_Dusk-v0.2 | Epiculous/Azure_Dusk-v0.2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-09 |  |  |  |
| open_llm_leaderboard_v2 | Epiculous/Crimson_Dawn-v0.2 | Epiculous/Crimson_Dawn-v0.2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-02 |  |  |  |
| open_llm_leaderboard_v2 | Epiculous/Violet_Twilight-v0.2 | Epiculous/Violet_Twilight-v0.2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | Marsouuu/MistralBase-4x7B-MoE-ECE-PRYMMAL-Martial | Marsouuu/MistralBase-4x7B-MoE-ECE-PRYMMAL-Martial | hf_id | text-generation | 24.16 | apache-2.0 | 2024-10-03 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.2-instruct-78b | MaziyarPanahi/calme-3.2-instruct-78b | hf_id | text-generation | 77.965 | other | 2024-11-19 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-3.1-instruct-78b | MaziyarPanahi/calme-3.1-instruct-78b | hf_id | text-generation | 77.965 | other | 2024-11-19 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.4-rys-78b | MaziyarPanahi/calme-2.4-rys-78b | hf_id | text-generation | 77.965 | mit | 2024-08-07 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.4-llama3-70b | MaziyarPanahi/calme-2.4-llama3-70b | hf_id | text-generation | 70.554 | llama3 | 2024-04-28 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.3-rys-78b | MaziyarPanahi/calme-2.3-rys-78b | hf_id | text-generation | 77.965 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.3-qwen2-72b | MaziyarPanahi/calme-2.3-qwen2-72b | hf_id | text-generation | 72.706 | other | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.3-llama3-70b | MaziyarPanahi/calme-2.3-llama3-70b | hf_id | text-generation | 70.554 | llama3 | 2024-04-27 |  |  |  |
| open_llm_leaderboard_v2 | MaziyarPanahi/calme-2.2-rys-78b | MaziyarPanahi/calme-2.2-rys-78b | hf_id | text-generation | 77.965 | mit | 2024-08-06 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Mistral-Nemo-Base-2407-v1-DPO2 | EpistemeAI/Fireball-Mistral-Nemo-Base-2407-v1-DPO2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-19 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v9.2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-12 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-12B | EpistemeAI/Fireball-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-20 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-12B-v1.13a-philosophers | EpistemeAI/Fireball-12B-v1.13a-philosophers | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-28 |  |  |  |
| open_llm_leaderboard_v2 | MTSAIR/MultiVerse_70B | MTSAIR/MultiVerse_70B | hf_id | text-generation | 72.289 | other | 2024-03-25 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8.9 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8.9 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8.7 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8.7 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-28 |  |  |  |
| open_llm_leaderboard_v2 | Luni/StarDust-12b-v2 | Luni/StarDust-12b-v2 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-01 |  |  |  |
| open_llm_leaderboard_v2 | Luni/StarDust-12b-v1 | Luni/StarDust-12b-v1 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-29 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-1.5-34B | 01-ai/Yi-1.5-34B | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-11 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-Nemo-12b-Instruct | VAGOsolutions/SauerkrautLM-Nemo-12b-Instruct | hf_id | text-generation | 12.248 | apache-2.0 | 2024-07-22 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-70B | BAAI/Infinity-Instruct-7M-Gen-Llama3_1-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-07-25 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-Phi-3-medium | VAGOsolutions/SauerkrautLM-Phi-3-medium | hf_id | text-generation | 13.96 | mit | 2024-06-09 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Phi-lthy4 | SicariusSicariiStuff/Phi-lthy4 | hf_id | text-generation | 11.933 | mit | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-SOLAR-Instruct | VAGOsolutions/SauerkrautLM-SOLAR-Instruct | hf_id | text-generation | 10.732 | cc-by-nc-4.0 | 2023-12-20 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Phi-Line_14B | SicariusSicariiStuff/Phi-Line_14B | hf_id | text-generation | 14.66 | mit | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Impish_QWEN_14B-1M | SicariusSicariiStuff/Impish_QWEN_14B-1M | hf_id |  | 14.77 | apache-2.0 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-v2-14b-DPO | VAGOsolutions/SauerkrautLM-v2-14b-DPO | hf_id |  | 14.77 | apache-2.0 | 2024-10-31 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-v2-14b-SFT | VAGOsolutions/SauerkrautLM-v2-14b-SFT | hf_id |  | 14.77 | apache-2.0 | 2024-10-25 |  |  |  |
| open_llm_leaderboard_v2 | Steelskull/L3.3-Nevoria-R1-70b | Steelskull/L3.3-Nevoria-R1-70b | hf_id | text-generation | 70.554 | other | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | Steelskull/L3.3-MS-Nevoria-70b | Steelskull/L3.3-MS-Nevoria-70b | hf_id | text-generation | 70.554 | other | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-1.5-34B-32K | 01-ai/Yi-1.5-34B-32K | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-15 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/SauerkrautLM-Mixtral-8x7B-Instruct | VAGOsolutions/SauerkrautLM-Mixtral-8x7B-Instruct | hf_id | text-generation | 46.703 | apache-2.0 | 2023-12-15 |  |  |  |
| open_llm_leaderboard_v2 | Sao10K/70B-L3.3-Cirrus-x1 | Sao10K/70B-L3.3-Cirrus-x1 | hf_id | text-generation | 70.554 | llama3.3 | 2025-01-06 |  |  |  |
| open_llm_leaderboard_v2 | Sao10K/L3-70B-Euryale-v2.1 | Sao10K/L3-70B-Euryale-v2.1 | hf_id | text-generation | 70.554 | cc-by-nc-4.0 | 2024-06-11 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V1-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V1-32B | hf_id | text-generation | 32.76 | apache-2.0 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT4-Gen5-gemma-2-9B | zelk12/MT4-Gen5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-28 |  |  |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3-70B-ShiningValiant2 | ValiantLabs/Llama3-70B-ShiningValiant2 | hf_id | text-generation | 70.554 | llama3 | 2024-04-20 |  |  |  |
| open_llm_leaderboard_v2 | Baptiste-HUVELLE-10/LeTriomphant2.2_ECE_iLAB | Baptiste-HUVELLE-10/LeTriomphant2.2_ECE_iLAB | hf_id |  | 72.706 | apache-2.0 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | BenevolenceMessiah/Yi-Coder-9B-Chat-Instruct-TIES-MoE-v1.0 | BenevolenceMessiah/Yi-Coder-9B-Chat-Instruct-TIES-MoE-v1.0 | hf_id | text-generation | 28.309 | apache-2.0 | 2024-09-21 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Korean-Superb-22B | Saxo/Linkbricks-Horizon-AI-Korean-Superb-22B | hf_id | text-generation | 22.247 | apache-2.0 | 2024-11-08 |  |  |  |
| open_llm_leaderboard_v2 | SenseLLM/ReflectionCoder-DS-33B | SenseLLM/ReflectionCoder-DS-33B | hf_id | text-generation | 33.34 | apache-2.0 | 2024-05-28 |  |  |  |
| open_llm_leaderboard_v2 | SenseLLM/ReflectionCoder-CL-34B | SenseLLM/ReflectionCoder-CL-34B | hf_id | text-generation | 33.744 | apache-2.0 | 2024-05-28 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Superb-27B | Saxo/Linkbricks-Horizon-AI-Superb-27B | hf_id | text-generation | 27.227 | apache-2.0 | 2024-12-04 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Korean-Superb-27B | Saxo/Linkbricks-Horizon-AI-Korean-Superb-27B | hf_id | text-generation | 27.227 | apache-2.0 | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Korean-Avengers-V3-27B | Saxo/Linkbricks-Horizon-AI-Korean-Avengers-V3-27B | hf_id | text-generation | 27.227 | apache-2.0 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Korean-Avengers-V2-27B | Saxo/Linkbricks-Horizon-AI-Korean-Avengers-V2-27B | hf_id | text-generation | 27.227 | apache-2.0 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V6-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V6-32B | hf_id | text-generation | 32.76 | apache-2.0 | 2025-01-01 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V5-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V5-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-31 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V4-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V4-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-31 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V3-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V3-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-31 |  |  |  |
| open_llm_leaderboard_v2 | Saxo/Linkbricks-Horizon-AI-Avengers-V2-32B | Saxo/Linkbricks-Horizon-AI-Avengers-V2-32B | hf_id | text-generation | 32.76 | apache-2.0 | 2024-12-30 |  |  |  |
| open_llm_leaderboard_v2 | AALF/gemma-2-27b-it-SimPO-37K-100steps | AALF/gemma-2-27b-it-SimPO-37K-100steps | hf_id | text-generation | 27.227 | gemma | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/Llama-3.1-SauerkrautLM-70b-Instruct | VAGOsolutions/Llama-3.1-SauerkrautLM-70b-Instruct | hf_id | text-generation | 70.554 | llama3.1 | 2024-07-29 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/qwen-carpmuscle-v0.4 | TheTsar1209/qwen-carpmuscle-v0.4 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-18 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/qwen-carpmuscle-v0.3 | TheTsar1209/qwen-carpmuscle-v0.3 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-28 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/qwen-carpmuscle-v0.2 | TheTsar1209/qwen-carpmuscle-v0.2 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-16 |  |  |  |
| open_llm_leaderboard_v2 | TheDrunkenSnail/Mother-of-Rhodia-12B | TheDrunkenSnail/Mother-of-Rhodia-12B | hf_id | text-generation | 12.248 | other | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | AALF/gemma-2-27b-it-SimPO-37K | AALF/gemma-2-27b-it-SimPO-37K | hf_id | text-generation | 27.227 | gemma | 2024-08-13 |  |  |  |
| open_llm_leaderboard_v2 | TheDrummer/Rocinante-12B-v1 | TheDrummer/Rocinante-12B-v1 | hf_id |  | 12.248 | other | 2024-08-14 |  |  |  |
| open_llm_leaderboard_v2 | TheDrummer/Cydonia-22B-v1.2 | TheDrummer/Cydonia-22B-v1.2 | hf_id |  | 22.247 | other | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-34B-200K | 01-ai/Yi-34B-200K | hf_id | text-generation | 34.389 | apache-2.0 | 2023-11-06 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-34B | 01-ai/Yi-34B | hf_id | text-generation | 34.389 | apache-2.0 | 2023-11-01 |  |  |  |
| open_llm_leaderboard_v2 | Trappu/Magnum-Picaro-0.7-v2-12b | Trappu/Magnum-Picaro-0.7-v2-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-11 |  |  |  |
| open_llm_leaderboard_v2 | ToastyPigeon/Sto-vo-kor-12B | ToastyPigeon/Sto-vo-kor-12B | hf_id |  | 12.248 | apache-2.0 | 2025-01-21 |  |  |  |
| open_llm_leaderboard_v2 | Undi95/MG-FinalMix-72B | Undi95/MG-FinalMix-72B | hf_id | text-generation | 72.706 | other | 2024-06-25 |  |  |  |
| open_llm_leaderboard_v2 | Undi95/Phi4-abliterated | Undi95/Phi4-abliterated | hf_id |  | 14.66 |  | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | VAGOsolutions/Llama-3-SauerkrautLM-70b-Instruct | VAGOsolutions/Llama-3-SauerkrautLM-70b-Instruct | hf_id | text-generation | 70.554 | other | 2024-04-24 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/qwen-carpmuscle-v0.4.1 | TheTsar1209/qwen-carpmuscle-v0.4.1 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-34B-Chat | 01-ai/Yi-34B-Chat | hf_id | text-generation | 34.389 | apache-2.0 | 2023-11-22 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-1.5-34B-Chat-16K | 01-ai/Yi-1.5-34B-Chat-16K | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-15 |  |  |  |
| open_llm_leaderboard_v2 | 01-ai/Yi-1.5-34B-Chat | 01-ai/Yi-1.5-34B-Chat | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-10 |  |  |  |
| open_llm_leaderboard_v2 | Azure99/blossom-v5.1-34b | Azure99/blossom-v5.1-34b | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-19 |  |  |  |
| open_llm_leaderboard_v2 | TeeZee/DoubleBagel-57B-v1.0 | TeeZee/DoubleBagel-57B-v1.0 | hf_id | text-generation | 56.703 | apache-2.0 | 2024-08-05 |  |  |  |
| open_llm_leaderboard_v2 | Tarek07/Thalassic-Alpha-LLaMa-70B | TareksGraveyard/Thalassic-Alpha-LLaMa-70B | hf_id | text-generation | 70.554 | llama3.3 | 2025-01-27 |  |  |  |
| open_llm_leaderboard_v2 | Tarek07/Progenitor-V1.1-LLaMa-70B | Tarek07/Progenitor-V1.1-LLaMa-70B | hf_id | text-generation | 70.554 | llama3.3 | 2025-01-24 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-72B | Qwen/Qwen2-72B | hf_id | text-generation | 72.706 | other | 2024-05-22 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0613-Llama3-70B | BAAI/Infinity-Instruct-3M-0613-Llama3-70B | hf_id | text-generation | 70.554 | apache-2.0 | 2024-06-27 |  |  |  |
| open_llm_leaderboard_v2 | 4season/final_model_test_v2 | 4season/final_model_test_v2 | hf_id | text-generation | 21.421 | apache-2.0 | 2024-05-20 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT1-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT1-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT2-Gen7-gemma-2-9B | zelk12/MT2-Gen7-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-22 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT2-Gen6-gemma-2-9B | zelk12/MT2-Gen6-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT2-Gen4-gemma-2-9B | zelk12/MT2-Gen4-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-15 |  |  |  |
| open_llm_leaderboard_v2 | WizardLMTeam/WizardLM-13B-V1.0 | WizardLMTeam/WizardLM-13B-V1.0 | hf_id | text-generation | 13.0 |  | 2023-05-13 |  |  |  |
| open_llm_leaderboard_v2 | CombinHorizon/huihui-ai-abliterated-Qwen2.5-32B-Inst-BaseMerge-TIES | CombinHorizon/huihui-ai-abliterated-Qwen2.5-32B-Inst-BaseMerge-TIES | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-07 |  |  |  |
| open_llm_leaderboard_v2 | CombinHorizon/huihui-ai-abliteratedV2-Qwen2.5-14B-Inst-BaseMerge-TIES | CombinHorizon/huihui-ai-abliteratedV2-Qwen2.5-14B-Inst-BaseMerge-TIES | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-07 |  |  |  |
| open_llm_leaderboard_v2 | CombinHorizon/zetasepic-abliteratedV2-Qwen2.5-32B-Inst-BaseMerge-TIES | CombinHorizon/zetasepic-abliteratedV2-Qwen2.5-32B-Inst-BaseMerge-TIES | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-07 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT5-Gen5-gemma-2-9B | zelk12/MT5-Gen5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | Weyaxi/Bagel-Hermes-2x34B | Weyaxi/Bagel-Hermes-2x34B | hf_id | text-generation | 60.814 | apache-2.0 | 2024-01-12 |  |  |  |
| open_llm_leaderboard_v2 | Weyaxi/Bagel-Hermes-34B-Slerp | Weyaxi/Bagel-Hermes-34B-Slerp | hf_id | text-generation | 34.389 | apache-2.0 | 2024-01-12 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-Math-72B-Instruct | Qwen/Qwen2.5-Math-72B-Instruct | hf_id | text-generation | 72.706 | other | 2024-09-16 |  |  |  |
| open_llm_leaderboard_v2 | Weyaxi/SauerkrautLM-UNA-SOLAR-Instruct | Weyaxi/SauerkrautLM-UNA-SOLAR-Instruct | hf_id | text-generation | 10.732 | cc-by-nc-4.0 | 2023-12-21 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Gen6-gemma-2-9B | zelk12/MT-Gen6-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Gen5-gemma-2-9B | zelk12/MT-Gen5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-Math-72B-Instruct | Qwen/Qwen2-Math-72B-Instruct | hf_id | text-generation | 72.706 | other | 2024-08-08 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2-72B-Instruct | Qwen/Qwen2-72B-Instruct | hf_id | text-generation | 72.706 | other | 2024-05-28 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Gen4-gemma-2-9B | zelk12/MT-Gen4-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/Qwen2.5-14B-Wernicke | CultriX/Qwen2.5-14B-Wernicke | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-21 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/Qwen2.5-14B-Wernicke-SFT | CultriX/Qwen2.5-14B-Wernicke-SFT | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-16 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/SeQwence-14B | CultriX/SeQwence-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2024-11-20 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/SeQwence-14B-EvolMerge | CultriX/SeQwence-14B-EvolMerge | hf_id | text-generation | 14.766 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/SeQwence-14Bv1 | CultriX/SeQwence-14Bv1 | hf_id | text-generation | 14.766 | apache-2.0 | 2024-11-24 |  |  |  |
| open_llm_leaderboard_v2 | Xclbr7/Hyena-12b | Xclbr7/Hyena-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT1-Gen6-gemma-2-9B | zelk12/MT1-Gen6-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/Qwen2.5-14B-HyperMarck-dl | CultriX/Qwen2.5-14B-HyperMarck-dl | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-16 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/Qwen2.5-14B-ReasoningMerge | CultriX/Qwen2.5-14B-ReasoningMerge | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-14B-Instruct-1M | Qwen/Qwen2.5-14B-Instruct-1M | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT1-Gen7-gemma-2-9B | zelk12/MT1-Gen7-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-19 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT1-Gen5-gemma-2-9B | zelk12/MT1-Gen5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-24 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT1-Gen4-gemma-2-9B | zelk12/MT1-Gen4-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Merge6-gemma-2-9B | zelk12/MT-Merge6-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-13 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Merge5-gemma-2-9B | zelk12/MT-Merge5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-30 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Merge4-gemma-2-9B | zelk12/MT-Merge4-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-21 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Max-Merge_02012025163610-gemma-2-9B | zelk12/MT-Max-Merge_02012025163610-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-02 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Gen7-gemma-2-9B | zelk12/MT-Gen7-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-15 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT-Gen6fix-gemma-2-9B | zelk12/MT-Gen6fix-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | CultriX/Qwen2.5-14B-Ultimav2 | CultriX/Qwen2.5-14B-Ultimav2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | 1024m/QWEN-14B-B100 | 1024m/QWEN-14B-B100 | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/PLLuM-12B-base | CYFRAGOVPL/PLLuM-12B-base-2412 | hf_id |  | 12.248 | apache-2.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | Tsunami-th/Tsunami-1.0-14B-Instruct | Tsunami-th/Tsunami-1.0-14B-Instruct | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-25 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MTM-Merge-gemma-2-9B | zelk12/MTM-Merge-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-01-01 |  |  |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/PLLuM-12B-chat | CYFRAGOVPL/PLLuM-12B-chat-2412 | hf_id | text-generation | 12.248 | apache-2.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | CausalLM/14B | CausalLM/14B | hf_id | text-generation | 14.0 | wtfpl | 2023-10-22 |  |  |  |
| open_llm_leaderboard_v2 | Changgil/K2S3-14b-v0.2 | Changgil/K2S3-14b-v0.2 | hf_id | text-generation | 14.352 | cc-by-nc-4.0 | 2024-06-17 |  |  |  |
| open_llm_leaderboard_v2 | BlackBeenie/Neos-Phi-3-14B-v0.1 | YeonwooSung/Neos-Phi-3-14B-v0.1 | hf_id | text-generation | 13.96 | apache-2.0 | 2024-11-27 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT3-Gen6-gemma-2-9B | zelk12/MT3-Gen6-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT3-Gen5-gemma-2-9B | zelk12/MT3-Gen5-gemma-2-9B | hf_id | text-generation | 10.159 | gemma | 2024-12-26 |  |  |  |
| open_llm_leaderboard_v2 | ClaudioItaly/Book-Gut12B | ClaudioItaly/Book-Gut12B | hf_id | text-generation | 12.248 | mit | 2024-09-12 |  |  |  |
| open_llm_leaderboard_v2 | Changgil/K2S3-v0.1 | Changgil/K2S3-v0.1 | hf_id | text-generation | 14.352 | cc-by-nc-4.0 | 2024-04-29 |  |  |  |
| open_llm_leaderboard_v2 | CombinHorizon/YiSM-blossom5.1-34B-SLERP | CombinHorizon/YiSM-blossom5.1-34B-SLERP | hf_id | text-generation | 34.389 | apache-2.0 | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | CombinHorizon/Josiefied-abliteratedV4-Qwen2.5-14B-Inst-BaseMerge-TIES | CombinHorizon/Josiefied-abliteratedV4-Qwen2.5-14B-Inst-BaseMerge-TIES | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-07 |  |  |  |
| open_llm_leaderboard_v2 | SaisExperiments/Not-So-Small-Alpaca-24B | SaisExperiments/Not-So-Small-Alpaca-24B | hf_id |  | 23.572 | apache-2.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | RubielLabarta/LogoS-7Bx2-MoE-13B-v0.2 | RubielLabarta/LogoS-7Bx2-MoE-13B-v0.2 | hf_id | text-generation | 12.879 | apache-2.0 | 2024-01-21 |  |  |  |
| open_llm_leaderboard_v2 | zelk12/MT3-Gen5-gemma-2-9B_v1 | zelk12/MT3-Gen5-gemma-2-9B_v1 | hf_id | text-generation | 10.159 | gemma | 2024-12-27 |  |  |  |
| open_llm_leaderboard_v2 | yam-peleg/Hebrew-Gemma-11B-Instruct | yam-peleg/Hebrew-Gemma-11B-Instruct | hf_id | text-generation | 10.475 | other | 2024-03-06 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Mistral-Nemo-Instruct-12B-Philosophy-Math | EpistemeAI/Mistral-Nemo-Instruct-12B-Philosophy-Math | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-15 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Corpus-14B-Exp | prithivMLmods/Megatron-Corpus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Magellanic-Opus-14B-Exp | prithivMLmods/Magellanic-Opus-14B-Exp | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-13 |  |  |  |
| open_llm_leaderboard_v2 | AbacusResearch/Jallabi-34B | AbacusResearch/Jallabi-34B | hf_id | text-generation | 34.389 | apache-2.0 | 2024-03-01 |  |  |  |
| open_llm_leaderboard_v2 | Aashraf995/QwenStock-14B | Aashraf995/QwenStock-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | Aashraf995/Gemma-Evo-10B | Aashraf995/Gemma-Evo-10B | hf_id | text-generation | 10.159 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | FINGU-AI/RomboUltima-32B | FINGU-AI/RomboUltima-32B | hf_id | text-generation | 33.247 | mit | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | FINGU-AI/QwQ-Buddy-32B-Alpha | FINGU-AI/QwQ-Buddy-32B-Alpha | hf_id | text-generation | 37.764 | mit | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | FINGU-AI/Phi-4-RRStock | FINGU-AI/Phi-4-RRStock | hf_id | text-generation | 12.275 | mit | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | FINGU-AI/Chocolatine-Fusion-14B | FINGU-AI/Chocolatine-Fusion-14B | hf_id | text-generation | 15.18 | mit | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | shadowml/Mixolar-4x7b | shadowml/Mixolar-4x7b | hf_id | text-generation | 36.099 | apache-2.0 | 2023-12-30 |  |  |  |
| open_llm_leaderboard_v2 | shuttleai/shuttle-3 | shuttleai/shuttle-3 | hf_id | text-generation | 72.706 | other | 2024-10-09 |  |  |  |
| open_llm_leaderboard_v2 | theprint/ReWiz-Nemo-12B-Instruct | theprint/ReWiz-Nemo-12B-Instruct | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-31 |  |  |  |
| open_llm_leaderboard_v2 | CausalLM/34b-beta | CausalLM/34b-beta | hf_id | text-generation | 34.389 | gpl-3.0 | 2024-02-06 |  |  |  |
| open_llm_leaderboard_v2 | sakaltcommunity/novablast-preview | sakaltcommunity/novablast-preview | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | togethercomputer/GPT-NeoXT-Chat-Base-20B | togethercomputer/GPT-NeoXT-Chat-Base-20B | hf_id | text-generation | 20.0 | apache-2.0 | 2023-03-03 |  |  |  |
| open_llm_leaderboard_v2 | saishf/Fimbulvetr-Kuro-Lotus-10.7B | saishf/Fimbulvetr-Kuro-Lotus-10.7B | hf_id | text-generation | 10.732 | cc-by-nc-4.0 | 2024-02-13 |  |  |  |
| open_llm_leaderboard_v2 | sequelbox/Llama3.1-70B-PlumChat | sequelbox/Llama3.1-70B-PlumChat | hf_id | text-generation | 70.554 | llama3.1 | 2024-11-17 |  |  |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-14b-Phi-3-medium-ORPO | Danielbrdz/Barcenas-14b-Phi-3-medium-ORPO | hf_id | text-generation | 13.96 | mit | 2024-06-15 |  |  |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-10b | Danielbrdz/Barcenas-10b | hf_id | text-generation | 10.306 | apache-2.0 | 2025-01-04 |  |  |  |
| open_llm_leaderboard_v2 | sumink/llamamerge | sumink/llamamerge | hf_id |  | 13.016 | llama3 | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-14b-phi-4 | Danielbrdz/Barcenas-14b-phi-4 | hf_id | text-generation | 14.66 | mit | 2025-01-19 |  |  |  |
| open_llm_leaderboard_v2 | suayptalha/Maestro-10B | suayptalha/Maestro-10B | hf_id | text-generation | 10.306 | other | 2025-01-31 |  |  |  |
| open_llm_leaderboard_v2 | sophosympatheia/Midnight-Miqu-70B-v1.5 | sophosympatheia/Midnight-Miqu-70B-v1.5 | hf_id | text-generation | 68.977 | other | 2024-03-11 |  |  |  |
| open_llm_leaderboard_v2 | speakleash/Bielik-11B-v2.3-Instruct | speakleash/Bielik-11B-v2.3-Instruct | hf_id | text-generation | 11.169 | apache-2.0 | 2024-08-30 |  |  |  |
| open_llm_leaderboard_v2 | Danielbrdz/Barcenas-14b-phi-4-v2 | Danielbrdz/Barcenas-14b-phi-4-v2 | hf_id | text-generation | 14.66 | mit | 2025-02-04 |  |  |  |
| open_llm_leaderboard_v2 | w4r10ck/SOLAR-10.7B-Instruct-v1.0-uncensored | w4r10ck/SOLAR-10.7B-Instruct-v1.0-uncensored | hf_id | text-generation | 10.732 | apache-2.0 | 2023-12-14 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Triangulum-10B | prithivMLmods/Triangulum-10B | hf_id | text-generation | 10.306 | llama3.1 | 2024-12-30 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-Hybrid-v1.2 | prithivMLmods/Viper-Coder-Hybrid-v1.2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-20 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Viper-Coder-Hybrid-v1.3 | prithivMLmods/Viper-Coder-Hybrid-v1.3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-21 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Opus-14B-2.1 | prithivMLmods/Megatron-Opus-14B-2.1 | hf_id | text-generation | 14.66 | llama3 | 2025-02-18 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Phi-4-Empathetic | prithivMLmods/Phi-4-Empathetic | hf_id | text-generation | 14.66 | mit | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Phi-4-Math-IO | prithivMLmods/Phi-4-Math-IO | hf_id | text-generation | 14.66 | mit | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Phi-4-QwQ | prithivMLmods/Phi-4-QwQ | hf_id | text-generation | 14.66 | mit | 2025-01-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Phi-4-o1 | prithivMLmods/Phi-4-o1 | hf_id | text-generation | 14.66 | mit | 2025-01-08 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Primal-Opus-14B-Optimus-v1 | prithivMLmods/Primal-Opus-14B-Optimus-v1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-02 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/ConfigurableSOLAR-10.7B | vicgalle/ConfigurableSOLAR-10.7B | hf_id | text-generation | 10.732 | apache-2.0 | 2024-03-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Sombrero-Opus-14B-Elite5 | prithivMLmods/Sombrero-Opus-14B-Elite5 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | upstage/SOLAR-10.7B-v1.0 | upstage/SOLAR-10.7B-v1.0 | hf_id | text-generation | 10.732 | apache-2.0 | 2023-12-12 |  |  |  |
| open_llm_leaderboard_v2 | EleutherAI/pythia-12b | EleutherAI/pythia-12b | hf_id | text-generation | 11.997 | apache-2.0 | 2023-02-28 |  |  |  |
| open_llm_leaderboard_v2 | upstage/SOLAR-10.7B-Instruct-v1.0 | upstage/SOLAR-10.7B-Instruct-v1.0 | hf_id | text-generation | 10.732 | cc-by-nc-4.0 | 2023-12-12 |  |  |  |
| open_llm_leaderboard_v2 | rootxhacker/Apollo-70B | rootxhacker/Apollo-70B | hf_id | text-generation | 70.554 | mit | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | rubenroy/Gilgamesh-72B | rubenroy/Gilgamesh-72B | hf_id | text-generation | 72.706 | other | 2025-06-04 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/ConfigurableBeagle-11B | vicgalle/ConfigurableBeagle-11B | hf_id | text-generation | 10.732 | apache-2.0 | 2024-02-17 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/CarbonBeagle-11B-truthy | vicgalle/CarbonBeagle-11B-truthy | hf_id | text-generation | 10.732 | apache-2.0 | 2024-02-10 |  |  |  |
| open_llm_leaderboard_v2 | prithivMLmods/Megatron-Opus-14B-2.0 | prithivMLmods/Megatron-Opus-14B-2.0 | hf_id | text-generation | 14.66 | llama3.1 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | vicgalle/CarbonBeagle-11B | vicgalle/CarbonBeagle-11B | hf_id | text-generation | 10.732 | cc-by-nc-sa-4.0 | 2024-01-21 |  |  |  |
| open_llm_leaderboard_v2 | qingy2024/QwQ-14B-Math-v0.2 | qingy2024/UwU-14B-Math-v0.2 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-20 |  |  |  |
| open_llm_leaderboard_v2 | qingy2024/Qwen2.5-Math-14B-Instruct-Preview | qingy2024/Qwen2.5-Math-14B-Instruct-Preview | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-01 |  |  |  |
| open_llm_leaderboard_v2 | BAAI/Infinity-Instruct-3M-0625-Llama3-70B | BAAI/Infinity-Instruct-3M-0625-Llama3-70B | hf_id | text-generation | 70.554 | apache-2.0 | 2024-07-09 |  |  |  |
| open_llm_leaderboard_v2 | dfurman/Llama-3-70B-Orpo-v0.1 | dfurman/Llama-3-70B-Orpo-v0.1 | hf_id | text-generation | 70.554 | llama3 | 2024-04-26 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/Oxyge1-33B | Sakalti/oxyge1-33B | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-08 |  |  |  |
| open_llm_leaderboard_v2 | Ro-xe/FMixIA-FrankenMerge-9.5B-PT-9 | Ro-xe/FMixIA-FrankenMerge-9.5B-PT-9 | hf_id |  | 14.141 | apache-2.0 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-14B | Sakalti/SJT-14B | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-12 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/RQwen-v0.2 | ehristoforu/RQwen-v0.2 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-24 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/RQwen-v0.1 | ehristoforu/RQwen-v0.1 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-11-24 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/ultiima-14B | Sakalti/ultiima-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/ultiima-32B | Sakalti/ultiima-32B | hf_id | text-generation | 32.764 | apache-2.0 | 2024-12-23 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/ultiima-72B | Sakalti/ultiima-72B | hf_id | text-generation | 72.706 | other | 2025-01-09 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/ultiima-72B-v1.5 | Sakalti/ultiima-72B-v1.5 | hf_id | text-generation | 72.706 | other | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | cloudyu/Mixtral_11Bx2_MoE_19B | cloudyu/Mixtral_11Bx2_MoE_19B | hf_id | text-generation | 19.188 | cc-by-nc-4.0 | 2023-12-31 |  |  |  |
| open_llm_leaderboard_v2 | Sao10K/Fimbulvetr-11B-v2 | Sao10K/Fimbulvetr-11B-v2 | hf_id | text-generation | 10.732 | cc-by-nc-4.0 | 2024-02-06 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/Saba2-14B-Preview | Sakalti/Saba2-14B-Preview | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-14 |  |  |  |
| open_llm_leaderboard_v2 | Sakalti/SJT-Moe2x7.5B | Sakalti/SJT-Moe2x7.5B | hf_id | text-generation | 13.401 | apache-2.0 | 2025-02-01 |  |  |  |
| open_llm_leaderboard_v2 | google/flan-t5-xxl | google/flan-t5-xxl | hf_id |  | 11.267 | apache-2.0 | 2022-10-21 |  |  |  |
| open_llm_leaderboard_v2 | Pinkstack/SuperThoughts-CoT-14B-16k-o1-QwQ | Pinkstack/Parm-2-CoT-14B-16k-o1-QwQ | hf_id | text-generation | 14.66 | mit | 2025-01-14 |  |  |  |
| open_llm_leaderboard_v2 | facebook/opt-30b | facebook/opt-30b | hf_id | text-generation | 30.0 | other | 2022-05-11 |  |  |  |
| open_llm_leaderboard_v2 | ehristoforu/rmoe-v1 | ehristoforu/rmoe-v1 | hf_id |  | 11.026 | mit | 2025-01-31 |  |  |  |
| open_llm_leaderboard_v2 | freewheelin/free-solar-evo-v0.11 | freewheelin/free-solar-evo-v0.11 | hf_id | text-generation | 10.732 | mit | 2024-04-24 |  |  |  |
| open_llm_leaderboard_v2 | freewheelin/free-solar-evo-v0.13 | freewheelin/free-solar-evo-v0.13 | hf_id | text-generation | 10.732 | mit | 2024-04-28 |  |  |  |
| open_llm_leaderboard_v2 | freewheelin/free-solar-evo-v0.1 | freewheelin/free-solar-evo-v0.1 | hf_id | text-generation | 10.732 | mit | 2024-04-18 |  |  |  |
| open_llm_leaderboard_v2 | freewheelin/free-evo-qwen72b-v0.8-re | freewheelin/free-evo-qwen72b-v0.8-re | hf_id | text-generation | 72.288 | mit | 2024-05-02 |  |  |  |
| open_llm_leaderboard_v2 | fluently-sets/reasoning-1-1k-demo | fluently-sets/reasoning-1-1k-demo | hf_id | text-generation | 14.77 | apache-2.0 | 2024-12-21 |  |  |  |
| open_llm_leaderboard_v2 | fluently-sets/FalconThink3-10B-IT | fluently-sets/FalconThink3-10B-IT | hf_id | text-generation | 10.306 | apache-2.0 | 2024-12-29 |  |  |  |
| open_llm_leaderboard_v2 | fhai50032/Unaligned-Thinker-PHI-4 | fhai50032/Unaligned-Thinker-PHI-4 | hf_id | text-generation | 14.66 | apache-2.0 | 2025-01-16 |  |  |  |
| open_llm_leaderboard_v2 | abacusai/bigyi-15b | abacusai/bigyi-15b | hf_id | text-generation | 15.058 | other | 2024-03-06 |  |  |  |
| open_llm_leaderboard_v2 | abacusai/bigstral-12b-32k | abacusai/bigstral-12b-32k | hf_id | text-generation | 12.476 | apache-2.0 | 2024-03-06 |  |  |  |
| open_llm_leaderboard_v2 | abacusai/Liberated-Qwen1.5-14B | abacusai/Liberated-Qwen1.5-14B | hf_id | text-generation | 14.0 | other | 2024-03-05 |  |  |  |
| open_llm_leaderboard_v2 | adamo1139/Yi-34B-200K-AEZAKMI-v2 | adamo1139/Yi-34B-200K-AEZAKMI-v2 | hf_id | text-generation | 34.389 | apache-2.0 | 2023-12-13 |  |  |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3-70B-Fireplace | ValiantLabs/Llama3-70B-Fireplace | hf_id | text-generation | 70.554 | llama3 | 2024-05-09 |  |  |  |
| open_llm_leaderboard_v2 | ValiantLabs/Llama3.1-70B-ShiningValiant2 | ValiantLabs/Llama3.1-70B-ShiningValiant2 | hf_id | text-generation | 70.554 | llama3.1 | 2024-10-30 |  |  |  |
| open_llm_leaderboard_v2 | aixonlab/Grey-12b | aixonlab/Grey-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-10-07 |  |  |  |
| open_llm_leaderboard_v2 | aixonlab/Aether-12b | aixonlab/Aether-12b | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-24 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-14B-it-restore | YOYO-AI/Qwen2.5-14B-it-restore | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-09 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-14B-YOYO-V4-p2 | YOYO-AI/Qwen2.5-14B-YOYO-V4-p2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-01 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-14B-YOYO-V4-p1 | YOYO-AI/Qwen2.5-14B-YOYO-V4-p1 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-27 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-14B-YOYO-V4 | YOYO-AI/Qwen2.5-14B-YOYO-V4 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-02 |  |  |  |
| open_llm_leaderboard_v2 | Xclbr7/Arcanum-12b | Xclbr7/Arcanum-12b | hf_id | text-generation | 12.248 | mit | 2024-09-17 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/Qwen2.5-14B-1M-YOYO-V3 | YOYO-AI/Qwen2.5-14B-YOYO-V3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-21 |  |  |  |
| open_llm_leaderboard_v2 | Xclbr7/caliburn-v2-12b | Xclbr7/caliburn-v2-12b | hf_id | text-generation | 12.248 | mit | 2024-09-16 |  |  |  |
| open_llm_leaderboard_v2 | WizardLMTeam/WizardLM-13B-V1.2 | WizardLMTeam/WizardLM-13B-V1.2 | hf_id | text-generation | 13.0 | llama2 | 2023-07-25 |  |  |  |
| open_llm_leaderboard_v2 | Vikhrmodels/Vikhr-Nemo-12B-Instruct-R-21-09-24 | Vikhrmodels/Vikhr-Nemo-12B-Instruct-R-21-09-24 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-20 |  |  |  |
| open_llm_leaderboard_v2 | Youlln/ECE-MIRAGE-1-15B | Youlln/ECE-MIRAGE-1-15B | hf_id | text-generation | 15.21 | apache-2.0 | 2025-02-10 |  |  |  |
| open_llm_leaderboard_v2 | Youlln/ECE-MIRAGE-1-12B | Youlln/ECE-MIRAGE-1-15B | hf_id | text-generation | 15.21 | apache-2.0 | 2025-02-10 |  |  |  |
| open_llm_leaderboard_v2 | WizardLMTeam/WizardLM-70B-V1.0 | WizardLMTeam/WizardLM-70B-V1.0 | hf_id | text-generation | 70.0 | llama2 | 2023-08-09 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V4 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V4 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-03-12 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V3 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V2 | YOYO-AI/ZYH-LLM-Qwen2.5-14B-V2 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-08 |  |  |  |
| open_llm_leaderboard_v2 | YOYO-AI/ZYH-LLM-Qwen2.5-14B | YOYO-AI/ZYH-LLM-Qwen2.5-14B | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | arcee-ai/Arcee-Blitz | arcee-ai/Arcee-Blitz | hf_id | text-generation | 23.572 | apache-2.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | arisin/orca-platypus-13B-slerp | arisin/orca-platypus-13B-slerp | hf_id |  | 13.016 | apache-2.0 | 2024-11-23 |  |  |  |
| open_llm_leaderboard_v2 | anthracite-org/magnum-v2.5-12b-kto | anthracite-org/magnum-v2.5-12b-kto | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | altomek/YiSM-34B-0rn | altomek/YiSM-34B-0rn | hf_id | text-generation | 34.389 | apache-2.0 | 2024-05-26 |  |  |  |
| open_llm_leaderboard_v2 | TheDrunkenSnail/Son-of-Rhodia | TheDrunkenSnail/Son-of-Rhodia | hf_id | text-generation | 12.248 | other | 2024-12-31 |  |  |  |
| open_llm_leaderboard_v2 | benhaotang/phi4-qwq-sky-t1 | benhaotang/phi4-qwq-sky-t1 | hf_id | text-generation | 14.66 | mit | 2025-01-17 |  |  |  |
| open_llm_leaderboard_v2 | SicariusSicariiStuff/Redemption_Wind_24B | SicariusSicariiStuff/Redemption_Wind_24B | hf_id |  | 23.572 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/nemo-carpmuscle-v0.1 | TheTsar1209/nemo-carpmuscle-v0.1 | hf_id | text-generation | 12.248 | apache-2.0 | 2024-08-15 |  |  |  |
| open_llm_leaderboard_v2 | TheTsar1209/qwen-carpmuscle-v0.1 | TheTsar1209/qwen-carpmuscle-v0.1 | hf_id | text-generation | 14.77 | apache-2.0 | 2024-10-05 |  |  |  |
| open_llm_leaderboard_v2 | Trappu/Nemo-Picaro-12B | Trappu/Nemo-Picaro-12B | hf_id | text-generation | 12.248 | apache-2.0 | 2024-09-10 |  |  |  |
| open_llm_leaderboard_v2 | nbeerbower/BigKartoffel-mistral-nemo-20B | nbeerbower/BigKartoffel-mistral-nemo-20B | hf_id | text-generation | 20.427 | apache-2.0 | 2025-03-04 |  |  |  |
| open_llm_leaderboard_v2 | mlabonne/Beyonder-4x7B-v3 | mlabonne/Beyonder-4x7B-v3 | hf_id | text-generation | 24.154 | cc-by-nc-4.0 | 2024-03-21 |  |  |  |
| open_llm_leaderboard_v2 | mistralai/Mistral-Large-Instruct-2411 | mistralai/Mistral-Large-Instruct-2411 | hf_id |  | 122.61 | other | 2024-11-14 |  |  |  |
| open_llm_leaderboard_v2 | mistral-community/Mixtral-8x22B-v0.1 | mistral-community/Mixtral-8x22B-v0.1 | hf_id | text-generation | 140.621 | apache-2.0 | 2024-04-10 |  |  |  |
| open_llm_leaderboard_v2 | mrm8488/phi-4-14B-grpo-limo | mrm8488/phi-4-14B-grpo-limo | hf_id | text-generation | 14.66 | apache-2.0 | 2025-02-12 |  |  |  |
| open_llm_leaderboard_v2 | mrm8488/phi-4-14B-grpo-gsm8k-3e | mrm8488/phi-4-14B-grpo-gsm8k-3e | hf_id | text-generation | 14.66 | apache-2.0 | 2025-02-11 |  |  |  |
| open_llm_leaderboard_v2 | LLM360/K2 | IFM/K2 | hf_id | text-generation | 65.286 | apache-2.0 | 2024-04-17 |  |  |  |
| open_llm_leaderboard_v2 | oobabooga/CodeBooga-34B-v0.1 | oobabooga/CodeBooga-34B-v0.1 | hf_id | text-generation | 33.744 | llama2 | 2023-10-19 |  |  |  |
| open_llm_leaderboard_v2 | ozone-ai/0x-lite | ozone-research/0x-lite | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | HelpingAI/Priya-10B | HelpingAI/Priya-10B | hf_id | text-generation | 10.211 | other | 2024-12-15 |  |  |  |
| open_llm_leaderboard_v2 | paloalma/ECE-TW3-JRGL-V1 | paloalma/ECE-TW3-JRGL-V1 | hf_id | text-generation | 68.977 | apache-2.0 | 2024-04-03 |  |  |  |
| open_llm_leaderboard_v2 | HuggingFaceH4/zephyr-orpo-141b-A35b-v0.1 | HuggingFaceH4/zephyr-orpo-141b-A35b-v0.1 | hf_id | text-generation | 140.621 | apache-2.0 | 2024-04-10 |  |  |  |
| open_llm_leaderboard_v2 | Jacoby746/Inf-Silent-Kunoichi-v0.2-2x7B | Jacoby746/Inf-Silent-Kunoichi-v0.2-2x7B | hf_id |  | 12.879 | apache-2.0 | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | Jacoby746/Proto-Athena-4x7B | Jacoby746/Proto-Athena-4x7B | hf_id |  | 24.154 | apache-2.0 | 2024-09-21 |  |  |  |
| open_llm_leaderboard_v2 | IDEA-CCNL/Ziya-LLaMA-13B-v1 | IDEA-CCNL/Ziya-LLaMA-13B-v1 | hf_id | text-generation | 13.0 | gpl-3.0 | 2023-05-16 |  |  |  |
| open_llm_leaderboard_v2 | INSAIT-Institute/BgGPT-Gemma-2-27B-IT-v1.0 | INSAIT-Institute/BgGPT-Gemma-2-27B-IT-v1.0 | hf_id | text-generation | 27.227 | gemma | 2024-11-15 |  |  |  |
| open_llm_leaderboard_v2 | Jacoby746/Casual-Magnum-34B | Jacoby746/Casual-Magnum-34B | hf_id |  | 34.389 | apache-2.0 | 2024-10-01 |  |  |  |
| open_llm_leaderboard_v2 | Jacoby746/Inf-Silent-Kunoichi-v0.1-2x7B | Jacoby746/Inf-Silent-Kunoichi-v0.1-2x7B | hf_id |  | 12.879 | apache-2.0 | 2024-09-19 |  |  |  |
| open_llm_leaderboard_v2 | invisietch/Nimbus-Miqu-v0.1-70B | invisietch/Nimbus-Miqu-v0.1-70B | hf_id | text-generation | 68.977 | unknown | 2024-06-30 |  |  |  |
| open_llm_leaderboard_v2 | invalid-coder/Sakura-SOLAR-Instruct-CarbonVillain-en-10.7B-v2-slerp | invalid-coder/Sakura-SOLAR-Instruct-CarbonVillain-en-10.7B-v2-slerp | hf_id | text-generation | 10.732 | apache-2.0 | 2024-01-10 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Captain-Eris-BMO_Violent-GRPO-v0.420 | Nitral-Archive/Captain-Eris-BMO_Violent-GRPO-v0.420 | hf_id | text-generation | 12.248 | other | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | jebcarter/psyonic-cetacean-20B | jebcarter/psyonic-cetacean-20B | hf_id | text-generation | 19.994 | other | 2023-11-28 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Captain-Eris_BMO-Violent-12B | ChaoticNeutrals/Captain-Eris_BMO-Violent-12B | hf_id | text-generation | 12.248 | other | 2025-02-23 |  |  |  |
| open_llm_leaderboard_v2 | Nitral-AI/Captain-Eris_Violet-GRPO-v0.420 | Nitral-AI/Captain-Eris_Violet-GRPO-v0.420 | hf_id | text-generation | 12.248 | other | 2025-02-17 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-2-14B-Instruct-v2.0b2 | jpacifico/Chocolatine-2-14B-Instruct-v2.0b2 | hf_id | text-generation | 14.766 | mit | 2025-01-23 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-2-14B-Instruct-v2.0.3 | jpacifico/Chocolatine-2-14B-Instruct-v2.0.3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-2-14B-Instruct-v2.0 | jpacifico/Chocolatine-2-14B-Instruct-v2.0 | hf_id | text-generation | 14.66 | mit | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-14B-Instruct-DPO-v1.3 | jpacifico/Chocolatine-14B-Instruct-DPO-v1.3 | hf_id | text-generation | 14.66 | mit | 2024-12-22 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-14B-Instruct-DPO-v1.2 | jpacifico/Chocolatine-14B-Instruct-DPO-v1.2 | hf_id | text-generation | 13.96 | mit | 2024-08-12 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-14B-Instruct-4k-DPO | jpacifico/Chocolatine-14B-Instruct-4k-DPO | hf_id | text-generation | 13.96 | mit | 2024-08-01 |  |  |  |
| open_llm_leaderboard_v2 | NLPark/AnFeng_v3.1-Avocet | NLPark/AnFeng_v3.1-Avocet | hf_id | text-generation | 34.393 | cc-by-nc-nd-4.0 | 2024-08-03 |  |  |  |
| open_llm_leaderboard_v2 | jeonsworld/CarbonVillain-en-10.7B-v4 | jeonsworld/CarbonVillain-en-10.7B-v4 | hf_id | text-generation | 10.732 | cc-by-nc-sa-4.0 | 2023-12-30 |  |  |  |
| open_llm_leaderboard_v2 | OpenAssistant/oasst-sft-1-pythia-12b | OpenAssistant/oasst-sft-1-pythia-12b | hf_id | text-generation | 12.0 | apache-2.0 | 2023-03-09 |  |  |  |
| open_llm_leaderboard_v2 | OmnicromsBrain/NeuralStar_FusionWriter_4x7b | OmnicromsBrain/NeuralStar_FusionWriter_4x7b | hf_id | text-generation | 24.154 | apache-2.0 | 2024-06-07 |  |  |  |
| open_llm_leaderboard_v2 | ibivibiv/colossus_120b | ibivibiv/colossus_120b | hf_id | text-generation | 117.749 | apache-2.0 | 2024-04-12 |  |  |  |
| open_llm_leaderboard_v2 | huggyllama/llama-65b | huggyllama/llama-65b | hf_id | text-generation | 65.286 | other | 2023-04-04 |  |  |  |
| open_llm_leaderboard_v2 | huggyllama/llama-13b | huggyllama/llama-13b | hf_id | text-generation | 13.016 | other | 2023-04-03 |  |  |  |
| open_llm_leaderboard_v2 | OpenBuddy/openbuddy-zero-56b-v21.2-32k | OpenBuddy/openbuddy-zero-56b-v21.2-32k | hf_id | text-generation | 56.707 | other | 2024-06-10 |  |  |  |
| open_llm_leaderboard_v2 | jpacifico/Chocolatine-2-14B-Instruct-v2.0b3 | jpacifico/Chocolatine-2-14B-Instruct-v2.0b3 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-01-25 |  |  |  |
| open_llm_leaderboard_v2 | OEvortex/HelpingAI-15B | HelpingAI/HelpingAI-15B | hf_id | text-generation | 15.323 | other | 2024-07-11 |  |  |  |
| open_llm_leaderboard_v2 | OEvortex/HelpingAI2.5-10B | HelpingAI/HelpingAI2.5-10B | hf_id | text-generation | 10.211 | other | 2024-11-17 |  |  |  |
| open_llm_leaderboard_v2 | ibivibiv/multimaster-7b-v6 | ibivibiv/multimaster-7b-v6 | hf_id | text-generation | 35.428 | apache-2.0 | 2024-02-24 |  |  |  |
| open_llm_leaderboard_v2 | mattshumer/ref_70_e3 | mattshumer/ref_70_e3 | hf_id | text-generation | 70.554 | llama3.1 | 2024-09-08 |  |  |  |
| open_llm_leaderboard_v2 | mattshumer/Reflection-Llama-3.1-70B | mattshumer/Reflection-Llama-3.1-70B | hf_id | text-generation | 70.554 | llama3.1 | 2024-09-05 |  |  |  |
| open_llm_leaderboard_v2 | lmsys/vicuna-13b-v1.3 | lmsys/vicuna-13b-v1.3 | hf_id | text-generation | 13.0 |  | 2023-06-18 |  |  |  |
| open_llm_leaderboard_v2 | migtissera/Llama-3-70B-Synthia-v3.5 | migtissera/Llama-3-70B-Synthia-v3.5 | hf_id | text-generation | 70.554 | llama3 | 2024-05-26 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v4 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v4 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-19 |  |  |  |
| open_llm_leaderboard_v2 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v5 | Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v5 | hf_id | text-generation | 14.766 | apache-2.0 | 2025-02-20 |  |  |  |
| open_llm_leaderboard_v2 | Xclbr7/caliburn-12b | Xclbr7/caliburn-12b | hf_id | text-generation | 12.248 | mit | 2024-09-14 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-gemma-2-27b-v-0.1.0 | NAPS-ai/naps-gemma-2-27b-v-0.1.0 | hf_id |  | 27.227 | apache-2.0 | 2024-11-11 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-gemma-2-27b-v0.1.0 | NAPS-ai/naps-gemma-2-27b-v0.1.0 | hf_id |  | 27.227 | apache-2.0 | 2024-11-11 |  |  |  |
| open_llm_leaderboard_v2 | kekmodel/StopCarbon-10.7B-v5 | kekmodel/StopCarbon-10.7B-v5 | hf_id | text-generation | 10.732 | cc-by-nc-sa-4.0 | 2023-12-30 |  |  |  |
| open_llm_leaderboard_v2 | NAPS-ai/naps-llama3.1-70B-v0.2-fp16 | NAPS-ai/naps-llama3.1-70B-v0.2-fp16 | hf_id |  | 70.761 | apache-2.0 | 2024-12-10 |  |  |  |
| open_llm_leaderboard_v2 | lars1234/Mistral-Small-24B-Instruct-2501-writer | lars1234/Mistral-Small-24B-Instruct-2501-writer | hf_id |  | 23.572 | apache-2.0 | 2025-03-06 |  |  |  |
| open_llm_leaderboard_v2 | ModelSpace/GemmaX2-28-9B-v0.1 | xiaomi-research/GemmaX2-28-9B-v0.1 | hf_id | translation | 10.159 | gemma | 2024-11-28 |  |  |  |
| ruler | Qwen2.5-14B-Instruct-1M (14B) | Qwen/Qwen2.5-14B-Instruct-1M | hf_id | text-generation | 14.77 | apache-2.0 | 2025-01-23 | ruler_128k=0.922 |  |  |
| ruler | EXAONE-4.0-32B (32B) | LGAI-EXAONE/EXAONE-4.0-32B | hf_id | text-generation | 32.003 | other | 2025-07-11 | ruler_128k=0.882 |  |  |
| ruler | Mistral-Large-2411 (123B) | mistralai/Mistral-Large-Instruct-2411 | hf_id |  | 122.61 | other | 2024-11-14 | ruler_128k=0.481 |  |  |
| ruler | Qwen2 (72B) | Qwen/Qwen2-72B-Instruct | hf_id | text-generation | 72.706 | other | 2024-05-28 | ruler_128k=0.537 |  |  |
| ruler | GradientAI/Llama3 (70B) | gradientai/Llama-3-70B-Instruct-Gradient-1048k | hf_id | text-generation | 70.554 | llama3 | 2024-05-03 | ruler_128k=0.721 |  |  |
| ruler | Mixtral-8x22B (39B/141B) | mistralai/Mixtral-8x22B-Instruct-v0.1 | hf_id |  | 140.63 | apache-2.0 | 2024-04-16 | ruler_128k=0.317 |  |  |
| ruler | Yi (34B) | 01-ai/Yi-34B-200K | hf_id | text-generation | 34.389 | apache-2.0 | 2023-11-06 | ruler_128k=0.773 |  |  |
| ruler | Phi3-medium (14B) | microsoft/Phi-3-medium-128k-instruct | hf_id | text-generation | 13.96 | mit | 2024-05-07 | ruler_128k=0.461 |  |  |
| ruler | Mixtral-8x7B (12.9B/46.7B) | mistralai/Mixtral-8x7B-Instruct-v0.1 | hf_id |  | 46.703 | apache-2.0 | 2023-12-10 | ruler_128k=0.445 |  |  |
| ruler | Mistral-Nemo | mistralai/Mistral-Nemo-Instruct-2407 | hf_id |  | 12.248 | apache-2.0 | 2024-07-17 | ruler_128k=0.19 |  |  |
| ruler | Qwen1.5 (72B) | Qwen/Qwen1.5-72B-Chat | hf_id | text-generation | 72.288 | other | 2024-01-30 | ruler_128k=0 |  |  |
| ruler | LongAlpaca (13B) | Yukang/LongAlpaca-13B | hf_id | text-generation | 13.016 |  | 2023-10-08 | ruler_128k=0 |  |  |
| videomme | LLaVA-Video (72B) | lmms-lab/LLaVA-Video-72B-Qwen2 | hf_id | text-generation | 73.181 | apache-2.0 | 2024-09-02 |  |  |  |
| videomme | ByteVideoLLM (14B) | Hon-Wong/ByteVideoLLM-14B | fuzzy_0.89 |  | 15.105 | apache-2.0 | 2024-10-13 |  |  |  |
| videomme | InternVL-Chat-V1.5 (20B) | OpenGVLab/InternVL-Chat-V1-5 | fuzzy_0.97 | image-text-to-text | 25.514 | mit | 2024-04-18 |  |  |  |
| voicebench | BR-Voice-Reasoner | brgroup/BR-Voice-Reasoner | name_exact | audio-text-to-text | 31.719 | apache-2.0 | 2026-09-03 |  |  |  |
| voicebench | LFG-3 | glenn2/LFG-3 | name_exact_of_2 | audio-text-to-text | 31.586 |  | 2026-08-06 |  |  |  |
| voicebench | LFG-2 | glenn2/LFG-2 | name_exact_of_3 | audio-text-to-text | 33.3 |  | 2026-06-30 |  |  |  |
| voicebench | Baichuan-Audio | baichuan-inc/Baichuan-Audio-Instruct | name_exact |  | 10.365 | apache-2.0 | 2025-02-24 |  |  |  |

## On the Hub and cataloged, but the name join missed (16)

| source | source_model | hf_id | how | pipeline_tag | params_b | license | created | scores | gguf_repos | tag_accepted |
|---|---|---|---|---|---|---|---|---|---|---|
| lmarena | Muse Glimmer | meta-models/Muse-Glimmer-30B | fuzzy_0.88 | image-text-to-text | 29.777 | apache-2.0 | 2026-08-09 | lmarena_text=1389 |  |  |
| lmarena | Mistral 7B Instruct | intfloat/e5-mistral-7b-instruct | fuzzy_0.94 | feature-extraction | 7.111 | mit | 2023-12-20 | lmarena_text=1023 |  |  |
| openvlm | CogVLM2-19B-Chat | zai-org/cogvlm2-llama3-chat-19B | hf_id | text-generation | 19.503 | other | 2024-05-16 |  |  |  |
| openvlm | CogVLM-17B-Chat | zai-org/cogvlm-chat-hf | hf_id | text-generation | 17.64 | apache-2.0 | 2023-11-16 |  |  |  |
| openvlm | LLaVA-v1-7B | liuhaotian/llava-v1.5-7b | fuzzy_0.90 | image-text-to-text | 7.0 |  | 2023-10-05 |  | second-state/Llava-v1.5-7B-GGUF |  |
| openvlm | LLaVA-OneVision-72B | lmms-lab/llava-onevision-qwen2-72b-ov-sft | hf_id | text-generation | 73.181 | apache-2.0 | 2024-08-06 |  |  |  |
| bigcodebench | Granite-Code-3B-Instruct | ibm-granite/granite-3b-code-instruct-2k | hf_id | text-generation | 3.483 | apache-2.0 | 2024-04-26 |  | mradermacher/granite-3b-code-instruct-i1-GGUF,mradermacher/granite-3b-code-instr |  |
| bigcodebench | Granite-Code-3B-Base | ibm-granite/granite-3b-code-base-2k | hf_id | text-generation | 3.483 | apache-2.0 | 2024-04-23 |  | mradermacher/granite-3b-code-base-i1-GGUF,SanctumAI/granite-3b-code-instruct-GGU |  |
| mteb_results | manu/bge-m3-custom-fr | manu/bge-fr-en | hf_id | sentence-similarity | 0.568 |  | 2024-04-11 | mteb_mean=0.6122 |  |  |
| open_llm_leaderboard_v2 | DeepMount00/Qwen2-1.5B-Ita_v2 | DeepMount00/Qwen2-1.5B-Ita | hf_id | text-generation | 1.544 | apache-2.0 | 2024-06-13 |  | QuantFactory/Qwen2-1.5B-Ita-GGUF,mradermacher/Qwen2-1.5B-Ita_v3-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | DeepMount00/Qwen2-1.5B-Ita_v3 | DeepMount00/Qwen2-1.5B-Ita | hf_id | text-generation | 1.544 | apache-2.0 | 2024-06-13 |  | QuantFactory/Qwen2-1.5B-Ita-GGUF,mradermacher/Qwen2-1.5B-Ita_v3-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | DeepMount00/Qwen2-1.5B-Ita_v5 | DeepMount00/Qwen2-1.5B-Ita | hf_id | text-generation | 1.544 | apache-2.0 | 2024-06-13 |  | QuantFactory/Qwen2-1.5B-Ita-GGUF,mradermacher/Qwen2-1.5B-Ita_v3-GGUF,mradermache |  |
| open_llm_leaderboard_v2 | allenai/OLMo-1.7-7B-hf | allenai/OLMo-7B-0424-hf | hf_id | text-generation | 6.888 | apache-2.0 | 2024-04-17 |  | mradermacher/OLMo-7B-0424-hf-i1-GGUF,mradermacher/OLMo-1.7-7B-hf-GGUF,mradermach |  |
| ruler | MegaBeam-Mistral (7B) | asp-prototyping/MegaBeam-Mistral-7B-512k | hf_id | text-generation | 7.242 | apache-2.0 | 2024-07-30 | ruler_128k=0.837 |  |  |
| videomme | VideoLLaMA 2 (72B) | DAMO-NLP-SG/VideoLLaMA3-2B | fuzzy_0.92 | video-text-to-text | 1.96 | apache-2.0 | 2025-01-21 |  |  |  |
| videomme | Video-XL (7B) | BAAI/Video-XL-2 | fuzzy_0.93 | video-text-to-text | 8.137 | apache-2.0 | 2025-05-30 |  |  |  |

## Cataloged, but the metric's task filter rejects the tag (73)

| source | source_model | hf_id | how | pipeline_tag | params_b | license | created | scores | gguf_repos | tag_accepted |
|---|---|---|---|---|---|---|---|---|---|---|
| epoch_benchmarks | Llama 3.1-405B | meta-llama/Llama-3.1-405B-FP8 | name | text-generation |  |  |  | gpqa_diamond=0.5092 |  | True |
| lmarena | NVIDIA-Nemotron-3-Ultra-550B-A55B (NVFP4) | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 | name | text-generation |  |  |  | lmarena_text=1446 |  | True |
| lmarena | NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (NVFP4) | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | name | image-text-to-text |  |  |  | lmarena_text=1407 |  | True |
| lmarena | NVIDIA-Nemotron-3-Super-120B-A12B | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | name | text-generation |  |  |  | lmarena_text=1377 |  | True |
| lmarena | NVIDIA-Nemotron-3-Nano-30B-A3B (BF16) | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | name | text-generation |  |  |  | lmarena_text=1348 |  | True |
| lmarena | Llama 3.3 Nemotron Super 49B v1.5 | nvidia/Llama-3_3-Nemotron-Super-49B-v1_5-FP8 | name | text-generation |  |  |  | lmarena_text=1338 |  | True |
| lmarena | NVIDIA-Nemotron-3.5-Lightning-30B-A3B (NVFP4) | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | name | text-generation |  |  |  | lmarena_text=1330 |  | True |
| openvlm | GLM-4v-9B | zai-org/glm-4v-9b | name |  |  |  |  |  |  | False |
| openvlm | Ovis-U1-3B | ATH-MaaS/Ovis-U1-3B | name | any-to-any |  |  |  |  |  | False |
| vbench | Wan2.2-T2V-A14B (Qwen prompt-optimized) | Wan-AI/Wan2.2-T2V-A14B | name | text-to-video |  |  |  |  |  | True |
| vbench | CogVideoX1.5-5B (5s SAT prompt-optimized) | zai-org/CogVideoX1.5-5B | name | text-to-video |  |  |  |  |  | True |
| vbench | CogVideoX-5B (SAT prompt-optimized) | zai-org/CogVideoX-5b | name | text-to-video |  |  |  |  |  | True |
| vbench | CogVideoX-2B (SAT prompt-optimized) | zai-org/CogVideoX-2b | name | text-to-video |  |  |  |  |  | True |
| vbench | LTX-2 (Diffusers) (w/o prompt-optimized) | Lightricks/LTX-2 | name | image-to-video |  |  |  |  |  | False |
| vbench | Wan2.2-TI2V-5B (Qwen prompt-optimized) | Wan-AI/Wan2.2-TI2V-5B | name | text-to-video |  |  |  |  |  | False |
| vbench | I2VGen-XL(trim-last-two-frames) | ali-vilab/i2vgen-xl | name | text-to-video |  |  |  |  |  | False |
| bigcodebench | CodeQwen1.5-7B | Qwen/CodeQwen1.5-7B-Chat | name | text-generation |  |  |  |  |  | True |
| bigcodebench | Mistral-7B-Instruct-v0.3 | unsloth/mistral-7b-instruct-v0.3 | name | text-generation |  |  |  |  |  | True |
| bigcodebench | CodeGeex4-All-9B | zai-org/codegeex4-all-9b | name | text-generation |  |  |  |  |  | True |
| bigcodebench | Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | name | text-generation |  |  |  |  |  | True |
| bigcodebench | Llama-3.1-70B-Instruct | meta-llama/Llama-3.1-70B-Instruct | name | text-generation |  |  |  |  |  | True |
| mteb_results | ManiacLabs/miniac-embed | SyzygyResearch/miniac-embed | name | sentence-similarity |  |  |  | mteb_mean=0.6208 |  | True |
| omnibench | VITA (8x7B) | VITA-MLLM/VITA | name |  |  |  |  |  |  | False |
| open_llm_leaderboard_v2 | ibm/PowerLM-3b | ibm-research/PowerLM-3b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | ibm/merlinite-7b | ibm-research/merlinite-7b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | gpt2 | openai-community/gpt2 | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | jebish7/Llama-3.1-8B-Instruct | meta-llama/Llama-3.1-8B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | jebish7/aya-expanse-8b | CohereLabs/aya-expanse-8b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | jebish7/gemma-2-2b-it | google/gemma-2-2b-it | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | jebish7/gemma-2-9b-it | google/gemma-2-9b-it | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | amazon/MegaBeam-Mistral-7B-300k | asp-prototyping/MegaBeam-Mistral-7B-300k | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.2-qwen2-7b | dphn/dolphin-2.9.2-qwen2-7b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/Dolphin3.0-Qwen2.5-0.5B | dphn/Dolphin3.0-Qwen2.5-0.5B | name |  |  |  |  |  |  | False |
| open_llm_leaderboard_v2 | cognitivecomputations/Dolphin3.0-R1-Mistral-24B | dphn/Dolphin3.0-R1-Mistral-24B | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9-llama3-8b | dphn/dolphin-2.9-llama3-8b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.1-llama-3-70b | dphn/dolphin-2.9.1-llama-3-70b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.1-yi-1.5-34b | dphn/dolphin-2.9.1-yi-1.5-34b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.1-yi-1.5-9b | dphn/dolphin-2.9.1-yi-1.5-9b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.2-Phi-3-Medium | dphn/dolphin-2.9.2-Phi-3-Medium | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.2-Phi-3-Medium-abliterated | dphn/dolphin-2.9.2-Phi-3-Medium-abliterated | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.2-qwen2-72b | dphn/dolphin-2.9.2-qwen2-72b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/Dolphin3.0-Llama3.2-1B | dphn/Dolphin3.0-Llama3.2-1B | name |  |  |  |  |  |  | False |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.3-Yi-1.5-34B-32k | dphn/dolphin-2.9.3-Yi-1.5-34B-32k | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.3-mistral-7B-32k | dphn/dolphin-2.9.3-mistral-7B-32k | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.3-mistral-nemo-12b | dphn/dolphin-2.9.3-mistral-nemo-12b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.4-gemma2-2b | dphn/dolphin-2.9.4-gemma2-2b | name |  |  |  |  |  |  | False |
| open_llm_leaderboard_v2 | cognitivecomputations/dolphin-2.9.4-llama3.1-8b | dphn/dolphin-2.9.4-llama3.1-8b | name |  |  |  |  |  |  | False |
| open_llm_leaderboard_v2 | aws-prototyping/MegaBeam-Mistral-7B-512k | asp-prototyping/MegaBeam-Mistral-7B-512k | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | braindao/Qwen2.5-14B-Instruct | Qwen/Qwen2.5-14B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | braindao/DeepSeek-R1-Distill-Qwen-14B | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | braindao/DeepSeek-R1-Distill-Qwen-7B | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | braindao/Qwen2.5-14B | Qwen/Qwen2.5-14B | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | unsloth/phi-4 | microsoft/phi-4 | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | AI-MO/NuminaMath-7B-TIR | project-numina/NuminaMath-7B-TIR | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | unsloth/Llama-3.2-1B-Instruct | meta-llama/Llama-3.2-1B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | AI-Sweden-Models/Llama-3-8B-instruct | unsloth/llama-3-8b-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | meta-llama/Llama-3.1-70B | meta-llama/Llama-3.1-70B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | mistralai/Mistral-7B-Instruct-v0.3 | unsloth/mistral-7b-instruct-v0.3 | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | THUDM/glm-4-9b | zai-org/glm-4-9b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | THUDM/glm-4-9b-chat-hf | zai-org/glm-4-9b-chat-hf | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-Coder-14B | Qwen/Qwen2.5-Coder-14B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-72B | Qwen/Qwen2.5-72B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-32B | Qwen/Qwen2.5-32B-Instruct | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | CohereForAI/aya-23-8B | CohereLabs/aya-23-8B | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | CohereForAI/aya-expanse-8b | CohereLabs/aya-expanse-8b | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | CohereForAI/c4ai-command-r-v01 | CohereLabs/c4ai-command-r-v01 | name | text-generation |  |  |  |  |  | True |
| open_llm_leaderboard_v2 | Qwen/Qwen2.5-Coder-32B | Qwen/Qwen2.5-Coder-32B-Instruct | name | text-generation |  |  |  |  |  | True |
| timm_imagenet | rdnet_tiny.nv_in1k | naver-ai/rdnet_tiny.nv_in1k | name | image-classification |  |  |  | imagenet_top1=0.8281 |  | True |
| videomme | VITA (8×7B) | VITA-MLLM/VITA | name |  |  |  |  |  |  | False |
| voicebench | Ultravox-v0.6-LLaMA-3.3-70B | fixie-ai/ultravox-v0_6-llama-3_3-70b | name | audio-text-to-text |  |  |  |  |  | False |
| voicebench | Ultravox-v0.5-LLaMA-3.1-8B | fixie-ai/ultravox-v0_5-llama-3_1-8b | name | audio-text-to-text |  |  |  |  |  | False |
| voicebench | Ultravox-v0.4.1-LLaMA-3.1-8B | fixie-ai/ultravox-v0_4_1-llama-3_1-8b | name | audio-text-to-text |  |  |  |  |  | False |
| voicebench | Step-Audio | stepfun-ai/Step-Audio-Chat | name | audio-text-to-text |  |  |  |  |  | False |

## Gated (82)

| source | source_model | hf_id | how | pipeline_tag | params_b | license | created | scores | gguf_repos | tag_accepted |
|---|---|---|---|---|---|---|---|---|---|---|
| epoch_benchmarks | Llama 2-70B | meta-llama/Llama-2-70b-hf | name_exact_of_2 | text-generation | 68.977 | llama2 | 2023-07-11 | gpqa_diamond=0.2633 |  |  |
| lmarena | Llama 4 Maverick 17B 128E Instruct | meta-llama/Llama-4-Maverick-17B-128E-Instruct | name_exact_of_5 | image-text-to-text | 401.584 | other | 2025-04-01 | lmarena_text=1287 |  |  |
| lmarena | Llama 3.1 405B Instruct (BF16) | meta-llama/Llama-3.1-405B-Instruct | name_exact_of_3 | text-generation | 405.853 | llama3.1 | 2024-07-16 | lmarena_text=1284 |  |  |
| lmarena | Llama 3.1 405B Instruct (FP8) | meta-llama/Llama-3.1-405B-Instruct | name_exact_of_3 | text-generation | 405.853 | llama3.1 | 2024-07-16 | lmarena_text=1282 |  |  |
| lmarena | Aya Expanse 32B | CohereLabs/aya-expanse-32b | name_exact_of_3 | text-generation | 32.296 | cc-by-nc-4.0 | 2024-10-23 | lmarena_text=1224 |  |  |
| lmarena | Falcon 180B Chat | tiiuae/falcon-180B-chat | name_exact_of_2 | text-generation | 179.523 | unknown | 2023-09-04 | lmarena_text=1054 |  |  |
| lmarena | Ideogram 4.0 (Quality) | EnExW/Ideogram-4.0 | name_exact |  |  |  | 2026-06-17 | t2i_arena=1198 |  |  |
| vbench | Vchitect-2.0 (VEnhancer) | Vchitect/Vchitect-2.0-2B | fuzzy_0.92 | text-to-video | 2.482 | apache-2.0 | 2024-09-03 |  |  |  |
| vbench | Vchitect-2.0-2B | Vchitect/Vchitect-2.0-2B | name_exact | text-to-video | 2.482 | apache-2.0 | 2024-09-03 |  |  |  |
| bigcodebench | CodeGemma-7B | google/codegemma-7b | hf_id | text-generation | 8.538 | gemma | 2024-03-21 |  | mradermacher/codegemma-7b-i1-GGUF,mradermacher/codegemma-7b-GGUF,MaziyarPanahi/c |  |
| bigcodebench | CodeGemma-7B-Instruct | google/codegemma-7b-it | hf_id | text-generation | 8.538 | gemma | 2024-03-21 |  | second-state/CodeGemma-7b-it-GGUF,MaziyarPanahi/codegemma-7b-it-GGUF,mradermache |  |
| bigcodebench | Command R+ | CohereLabs/c4ai-command-r-plus | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-04-03 |  |  |  |
| bigcodebench | C4AI-Command-R-08-2024 | CohereLabs/c4ai-command-r-08-2024 | hf_id | text-generation | 32.296 | cc-by-nc-4.0 | 2024-08-19 |  |  |  |
| bigcodebench | Llama-4-Maverick | meta-llama/Llama-4-Maverick-17B-128E-Instruct | hf_id | image-text-to-text | 401.584 | other | 2025-04-01 |  |  |  |
| longbench_v2 | Mistral Large 2 (2024-07-24) | mistralai/Mistral-Large-Instruct-2407 | hf_id |  | 122.61 | other | 2024-07-24 |  |  |  |
| longbench_v2 | Command R+ (2024-08-30) | CohereLabs/c4ai-command-r-plus-08-2024 | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | h2oai/h2o-danube3.1-4b-chat | h2oai/h2o-danube3.1-4b-chat | hf_id | text-generation | 3.962 | apache-2.0 | 2024-11-29 |  | mradermacher/h2o-danube3.1-4b-chat-i1-GGUF,mradermacher/h2o-danube3.1-4b-chat-GG |  |
| open_llm_leaderboard_v2 | dwikitheduck/gen-try1 | dwikitheduck/gen-try1 | hf_id |  | 14.77 | apache-2.0 | 2024-11-11 |  |  |  |
| open_llm_leaderboard_v2 | lunahr/thea-v2-3b-50r | lunahr/unavailablemodel-thea-v2-3b-50r | hf_id | text-generation | 3.213 | llama3.2 | 2024-12-13 |  |  |  |
| open_llm_leaderboard_v2 | dwikitheduck/gen-inst-1 | dwikitheduck/gen-inst-1 | hf_id |  | 14.77 | apache-2.0 | 2024-11-18 |  |  |  |
| open_llm_leaderboard_v2 | ai4bharat/Airavata | ai4bharat/Airavata | hf_id | text-generation | 6.87 | llama2 | 2024-01-13 |  | mradermacher/Airavata-i1-GGUF,mradermacher/Airavata-GGUF,dhruvk29/Airavata-Q4_K_ |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.03-8B-Philos | EpistemeAI2/Fireball-Alpaca-Llama3.1.03-8B-Philos | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-04 |  | mradermacher/Fireball-Alpaca-Llama3.1.03-8B-Philos-i1-GGUF,mradermacher/Fireball |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-RE1-V2A | EpistemeAI/ReasoningCore-3B-RE1-V2A | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-24 |  | mradermacher/ReasoningCore-3B-RE1-V2A-GGUF,DevQuasar-9/EpistemeAI.ReasoningCore- |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-12B-v1.2 | EpistemeAI2/Fireball-12B-v1.2 | hf_id | text-generation | 12.0 | apache-2.0 | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1-8B-Philos | EpistemeAI2/Fireball-Alpaca-Llama3.1-8B-Philos | hf_id | text-generation | 8.0 | apache-2.0 | 2024-08-29 |  | mradermacher/Fireball-Alpaca-Llama3.1-8B-Philos-i1-GGUF,QuantFactory/Fireball-Al |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.01-8B-Philos | EpistemeAI2/Fireball-Alpaca-Math-Llama-3.1-8B-Philos | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-03 |  | mradermacher/Fireball-Alpaca-Llama3.1.01-8B-Philos-i1-GGUF,mradermacher/Fireball |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-MathMistral-Nemo-Base-2407-v2dpo | EpistemeAI2/Fireball-MathMistral-Nemo-Base-2407-v2dpo | hf_id | text-generation |  | apache-2.0 | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-ORPO | EpistemeAI/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-ORPO | hf_id | text-generation | 3.213 | apache-2.0 | 2025-01-31 |  | mradermacher/Reasoning-Llama-3.2-3B-Math-Instruct-RE1-ORPO-i1-GGUF,mradermacher/ |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-1.0-3B-Instruct-r01-Reflect-Math | EpistemeAI/ReasoningCore-1.0-3B-Instruct-r01-Reflect-Math | hf_id | text-generation | 3.213 | llama3.2 | 2025-03-08 |  | mradermacher/ReasoningCore-1.0-3B-Instruct-r01-Reflect-Math-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/ReasoningCore-3B-Instruct-r01-Reflect | EpistemeAI/ReasoningCore-3B-Instruct-r01-Reflect | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-28 |  | mradermacher/ReasoningCore-3B-Instruct-r01-Reflect-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/DeepThinkers-Phi4 | EpistemeAI/DeepThinkers-Phi4 | hf_id | text-generation | 14.66 | mit | 2025-02-28 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code-ds-auto | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code-ds-auto | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-14 |  | brunopio/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code-ds-auto-Q4_K_ |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-21 |  | bartowski/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Math | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Math | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-23 |  | mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Math-i1-GGUF,mradermacher/Fireb |  |
| open_llm_leaderboard_v2 | Sao10K/MN-12B-Lyra-v3 | Sao10K/MN-12B-Lyra-v3 | hf_id |  | 12.248 | cc-by-nc-4.0 | 2024-08-27 |  |  |  |
| open_llm_leaderboard_v2 | 1-800-LLMs/Qwen-2.5-14B-Hindi-Custom-Instruct | 1-800-LLMs/Qwen-2.5-14B-Hindi-Custom-Instruct | hf_id | text-generation | 14.77 | apache-2.0 | 2025-02-05 |  |  |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/PLLuM-12B-nc-base | CYFRAGOVPL/PLLuM-12B-nc-base-2412 | hf_id |  | 12.248 | cc-by-nc-4.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | CYFRAGOVPL/PLLuM-12B-nc-chat | CYFRAGOVPL/PLLuM-12B-nc-chat-2412 | hf_id | text-generation | 12.248 | cc-by-nc-4.0 | 2025-02-07 |  |  |  |
| open_llm_leaderboard_v2 | CohereForAI/c4ai-command-r7b-12-2024 | CohereLabs/c4ai-command-r7b-12-2024 | hf_id | text-generation | 8.028 | cc-by-nc-4.0 | 2024-12-11 |  | bartowski/c4ai-command-r7b-12-2024-GGUF,oncu/c4ai-command-r7b-12-2024-GGUF,matri |  |
| open_llm_leaderboard_v2 | EpistemeAI/OpenReasoner-Llama-3.2-3B-rs1.0 | EpistemeAI/OpenReasoner-Llama-3.2-3B-rs1.0 | hf_id | text-generation | 3.213 | llama3.2 | 2025-02-14 |  | mradermacher/OpenReasoner-Llama-3.2-3B-rs1.0-GGUF,mradermacher/OpenReasoner-Llam |  |
| open_llm_leaderboard_v2 | EpistemeAI/Reasoning-Llama-3.2-1B-Instruct-v1.2 | EpistemeAI/Reasoning-Llama-3.2-1B-Instruct-v1.2 | hf_id | text-generation | 1.236 | apache-2.0 | 2025-02-04 |  | mradermacher/Reasoning-Llama-3.2-1B-Instruct-v1.2-i1-GGUF,mradermacher/Reasoning |  |
| open_llm_leaderboard_v2 | 1-800-LLMs/Qwen-2.5-14B-Hindi | 1-800-LLMs/Qwen-2.5-14B-Hindi | hf_id |  | 14.77 | mit | 2025-02-03 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-diverg | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-diverg | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-13 |  | mradermacher/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-dive |  |
| open_llm_leaderboard_v2 | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Empath | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Empath | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-13 |  | mradermacher/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Empa |  |
| open_llm_leaderboard_v2 | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Logic | EpistemeAI/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Logic | hf_id | text-generation | 8.03 | apache-2.0 | 2024-12-13 |  | mradermacher/Polypsyche-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-auto-Logi |  |
| open_llm_leaderboard_v2 | AI-Sweden-Models/gpt-sw3-40b | AI-Sweden-Models/gpt-sw3-40b | hf_id | text-generation | 39.927 | other | 2023-02-22 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.04-8B-Philos | EpistemeAI2/Fireball-Alpaca-Llama3.1.04-8B-Philos | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-05 |  | mradermacher/Fireball-Alpaca-Llama3.1.04-8B-Philos-i1-GGUF,mradermacher/Fireball |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Llama-3.1-8B-Philos-Reflection | EpistemeAI2/Fireball-Llama-3.1-8B-Philos-Reflection | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-17 |  | mradermacher/Fireball-Llama-3.1-8B-Philos-Relection-i1-GGUF,mradermacher/Firebal |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R1 | EpistemeAI2/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R1 | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-13 |  | mradermacher/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R1-i1-GGUF,mradermacher/Fir |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.08-8B-C-R1-KTO-Reflection | EpistemeAI2/Fireball-Alpaca-Llama3.1.08-8B-C-R1-KTO-Reflection | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-16 |  | mradermacher/Fireball-Alpaca-Llama3.1.08-8B-C-R1-KTO-Relection-i1-GGUF,mradermac |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.07-8B-Philos-Math | EpistemeAI2/Fireball-Alpaca-Llama3.1.07-8B-Philos-Math | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-10 |  | mradermacher/Fireball-Alpaca-Llama3.1.07-8B-Philos-Math-i1-GGUF,mradermacher/Fir |  |
| open_llm_leaderboard_v2 | EpistemeAI2/Fireball-Alpaca-Llama3.1.06-8B-Philos-dpo | EpistemeAI2/Fireball-Alpaca-Llama3.1.06-8B-Philos-dpo | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-09 |  | mradermacher/Fireball-Alpaca-Llama3.1.06-8B-Philos-dpo-i1-GGUF,mradermacher/Fire |  |
| open_llm_leaderboard_v2 | CohereForAI/aya-23-35B | CohereLabs/aya-23-35B | hf_id | text-generation | 34.981 | cc-by-nc-4.0 | 2024-05-19 |  |  |  |
| open_llm_leaderboard_v2 | CohereForAI/aya-expanse-32b | CohereLabs/aya-expanse-32b | hf_id | text-generation | 32.296 | cc-by-nc-4.0 | 2024-10-23 |  |  |  |
| open_llm_leaderboard_v2 | CohereForAI/c4ai-command-r-plus | CohereLabs/c4ai-command-r-plus | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-04-03 |  |  |  |
| open_llm_leaderboard_v2 | CohereForAI/c4ai-command-r-plus-08-2024 | CohereLabs/c4ai-command-r-plus-08-2024 | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-08-21 |  |  |  |
| open_llm_leaderboard_v2 | ContactDoctor/Bio-Medical-3B-CoT-012025 | ContactDoctor/Bio-Medical-3B-CoT-012025 | hf_id | text-generation | 3.085 | other | 2025-01-06 |  | mradermacher/Bio-Medical-3B-CoT-012025-GGUF,mradermacher/Bio-Medical-3B-CoT-0120 |  |
| open_llm_leaderboard_v2 | ContactDoctor/Bio-Medical-Llama-3-8B | ContactDoctor/Bio-Medical-Llama-3-8B | hf_id | text-generation | 8.03 | other | 2024-08-09 |  | mradermacher/Bio-Medical-Llama-3.1-8B-i1-GGUF,mradermacher/Bio-Medical-Llama-3-8 |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code | hf_id | text-generation | 8.0 | apache-2.0 | 2024-10-04 |  | QuantFactory/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-GGUF,mr |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K | hf_id | text-generation | 8.0 | apache-2.0 | 2024-09-26 |  | mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-i1-GGUF,mrader |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-0.001-128K-auto | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-0.001-128K-auto | hf_id | text-generation | 8.03 | apache-2.0 | 2024-11-14 |  | mradermacher/Fireball-Meta-Llama-3.1-8B-Instruct-0.001-128K-auto-i1-GGUF,mraderm |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds | hf_id | text-generation | 8.03 | llama3.1 | 2024-10-14 |  | legolasyiu/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.003-128K-code-ds-Q8_0-GGU |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R2 | EpistemeAI/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R2 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-14 |  | mradermacher/Fireball-Alpaca-Llama3.1.08-8B-Philos-C-R2-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Alpaca-Llama-3.1-8B-Philos-DPO-200 | EpistemeAI/Fireball-Alpaca-Llama-3.1-8B-Philos-DPO-200 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-09-16 |  | mradermacher/Fireball-Alpaca-Llama-3.1-8B-Philos-DPO-200-GGUF |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO | EpistemeAI/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO | hf_id | text-generation | 8.03 | apache-2.0 | 2024-10-08 |  | mradermacher/Fireball-Meta-Llama-3.2-8B-Instruct-agent-003-128k-code-DPO-i1-GGUF |  |
| open_llm_leaderboard_v2 | 1024m/PHI-4-Hindi | 1024m/PHI-4-Hindi | hf_id |  | 14.66 | mit | 2025-02-06 |  |  |  |
| open_llm_leaderboard_v2 | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code-COT | EpistemeAI/Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code-COT | hf_id | text-generation | 8.0 | apache-2.0 | 2024-10-11 |  | DevQuasar-3/EpistemeAI.Fireball-Meta-Llama-3.1-8B-Instruct-Agent-0.004-128K-code |  |
| open_llm_leaderboard_v2 | EpistemeAI/DeepPhi-3.5-mini-instruct | EpistemeAI/DeepPhi-3.5-mini-instruct | hf_id | text-generation | 3.821 | mit | 2025-02-28 |  | DevQuasar-9/EpistemeAI.DeepPhi-3.5-mini-instruct-GGUF,mradermacher/DeepPhi-3.5-m |  |
| open_llm_leaderboard_v2 | EpistemeAI/Athena-gemma-2-2b-it-Philos | EpistemeAI/Athena-gemma-2-2b-it-Philos | hf_id | text-generation | 2.0 | apache-2.0 | 2024-09-05 |  | mradermacher/Athena-gemma-2-2b-it-Philos-i1-GGUF,mradermacher/Athena-gemma-2-2b- |  |
| open_llm_leaderboard_v2 | EpistemeAI/Athena-gemma-2-2b-it | EpistemeAI/Athena-gemma-2-2b-it | hf_id | text-generation | 2.0 | apache-2.0 | 2024-08-29 |  | mradermacher/Athena-codegemma-2-9b-it-GGUF,mradermacher/Athena-codegemma-2-9b-it |  |
| open_llm_leaderboard_v2 | Spestly/Atlas-Pro-7B-Preview | aayanmishra-ml/Athena-R3-7B | hf_id | text-generation | 7.616 | mit | 2025-01-27 |  | mradermacher/Atlas-Pro-7B-Preview-i1-GGUF,mradermacher/Atlas-Pro-7B-Preview-GGUF |  |
| open_llm_leaderboard_v2 | jiviai/medX_v2 | jiviai/medX_v2 | hf_id | text-generation | 8.03 | apache-2.0 | 2024-05-31 |  | mradermacher/medX_v2-i1-GGUF,mradermacher/medX_v2-GGUF,jorgedelpozolerida/medX_v |  |
| open_llm_leaderboard_v2 | meta-llama/Llama-2-70b-hf | meta-llama/Llama-2-70b-hf | hf_id | text-generation | 68.977 | llama2 | 2023-07-11 |  |  |  |
| open_llm_leaderboard_v2 | meta-llama/Llama-2-70b-chat-hf | meta-llama/Llama-2-70b-chat-hf | hf_id | text-generation | 68.977 | llama2 | 2023-07-14 |  |  |  |
| open_llm_leaderboard_v2 | meta-llama/Llama-2-13b-hf | meta-llama/Llama-2-13b-hf | hf_id | text-generation | 13.016 | llama2 | 2023-07-13 |  |  |  |
| ruler | Jamba-1.5-large (94B/398B) | ai21labs/AI21-Jamba-Large-1.5 | hf_id | text-generation | 398.555 | other | 2024-08-19 | ruler_128k=0.951 |  |  |
| ruler | Jamba-1.5-mini (12B/52B) | ai21labs/AI21-Jamba-Mini-1.5 | hf_id | text-generation | 51.57 | other | 2024-08-19 | ruler_128k=0.9 |  |  |
| ruler | Command-R-plus-0824 (104B) | CohereLabs/c4ai-command-r-plus-08-2024 | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-08-21 | ruler_128k=0.646 |  |  |
| ruler | Command-R-plus (104B) | CohereLabs/c4ai-command-r-plus | hf_id | text-generation | 103.811 | cc-by-nc-4.0 | 2024-04-03 | ruler_128k=0.631 |  |  |
| ruler | Command-R-0824 (32B) | CohereLabs/c4ai-command-r-08-2024 | hf_id | text-generation | 32.296 | cc-by-nc-4.0 | 2024-08-19 | ruler_128k=0.747 |  |  |
| ruler | Command-R (35B) | CohereLabs/c4ai-command-r-v01 | hf_id | text-generation | 34.981 | cc-by-nc-4.0 | 2024-03-11 | ruler_128k=0.76 |  |  |
| ruler | Mistral-Large-2407 (123B) | mistralai/Mistral-Large-Instruct-2407 | hf_id |  | 122.61 | other | 2024-07-24 | ruler_128k=0.237 |  |  |
