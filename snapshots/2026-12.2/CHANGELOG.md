# Changelog: 2026-12 -> 2026-12.2

| Count | Before | After | Change |
|---|---:|---:|---:|
| models | 5,225 | 5,127 | -98 |
| edge models | 4,077 | 3,981 | -96 |
| reference models | 1,148 | 1,146 | -2 |
| records (all files) | 16,965 | 16,691 | -274 |
| records, load-time int8 (torch_dynamic) | 1,752 | 1,576 | -176 |
| records, files on the Hub | 15,213 | 15,115 | -98 |
| matrix cells | 59,150 | 57,280 | -1,870 |
| cells that fit or are tight | 46,849 | 43,450 | -3,399 |
| speed entries (records) | 78,141 | 60,131 | -18,010 |
| references | 89 | 89 | +0 |

## Models removed (98)

- 99eren99/piper-turkish-tts
- APEXE3HQ/ae3-tl
- AXERA-TECH/YOLO-World-V2
- AlayaLab/AlayaWorld
- AutowareFoundation/lidar_centerpoint
- BritishWerewolf/U-2-Netp
- FireRedTeam/FireRedLID
- HeartMuLa/HeartMuLaGen
- ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Manjushri/pornworks-real-porn-photo-realistic-nsfw-sdxl-and-pony-chekpoint
- NeuML/ljspeech-jets-onnx
- NexaAI/paddleocr-npu
- PaddlePaddle/PP-DocLayoutV2
- PaddlePaddle/PP-DocLayoutV3
- PaddlePaddle/PP-DocLayoutV4
- PaddlePaddle/PP-DocLayout_plus-L
- PaddlePaddle/PP-LCNet_x1_0_doc_ori
- PaddlePaddle/PP-OCRv5_mobile_det
- PaddlePaddle/PP-OCRv5_mobile_rec
- PaddlePaddle/PP-OCRv5_server_det
- PaddlePaddle/PP-OCRv5_server_rec
- PaddlePaddle/PP-OCRv6_medium_det
- PaddlePaddle/PP-OCRv6_medium_det_onnx
- PaddlePaddle/PP-OCRv6_medium_rec
- PaddlePaddle/PP-OCRv6_medium_rec_onnx
- PaddlePaddle/PP-OCRv6_small_det
- PaddlePaddle/PP-OCRv6_small_det_onnx
- PaddlePaddle/PP-OCRv6_small_rec
- PaddlePaddle/PP-OCRv6_small_rec_onnx
- PaddlePaddle/PP-OCRv6_tiny_det
- PaddlePaddle/PP-OCRv6_tiny_det_onnx
- PaddlePaddle/PP-OCRv6_tiny_rec
- PaddlePaddle/PP-OCRv6_tiny_rec_onnx
- PaddlePaddle/UVDoc
- PaddlePaddle/korean_PP-OCRv5_mobile_rec
- Qdrant/Splade_PP_en_v1
- Qdrant/all-MiniLM-L6-v2-onnx
- Qdrant/all_miniLM_L6_v2_with_attentions
- Qdrant/clip-ViT-B-32-vision
- Qdrant/paraphrase-multilingual-MiniLM-L12-v2-onnx-Q
- Qdrant/resnet50-onnx
- Remtir/AksonOCR-Lite
- RightNowAI/RightNow-Mini
- Smite79/MiniMax-H3-Longvideos
- Supertone/supertonic-2
- Supertone/supertonic-3
- TeraSpace/TeraTTSv2
- Wespeaker/wespeaker-voxceleb-resnet34-LM
- Xenova/gelan-c_all
- Xenova/modnet
- ai-coustics/quail-multi-speaker
- ai-coustics/quail-voice-focus
- ai-coustics/rook-multi-speaker
- breezedeus/pix2text-mfr
- eduardem/piper-liana-romanian
- griko/gender_cls_svm_ecapa_voxceleb
- hooman650/bge-m3-onnx-o4
- iapp/OpenThai2.1-ASR-Streaming-20261202
- inclusionAI/Duo-1.0-distill
- istupakov/gigaam-v2-onnx
- ivrit-ai/pyannote-speaker-diarization-3.1
- joeygambino/MiniMax-H3-Multishot-Workflow
- l0wgear/manga-ocr-2025-onnx
- litert-community/NIMA-LiteRT
- litert-community/Neo_Dragon
- mohammed/fastconformer-quran-ar
- nvidia/diar_streaming_sortformer_4spk-v2.1
- nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0
- nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- nvidia/stt_en_conformer_ctc_large
- nvidia/stt_en_conformer_ctc_small
- nvidia/stt_en_fastconformer_ctc_large
- nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- nvidia/stt_en_fastconformer_transducer_large
- onnx-community/ISNet-ONNX
- onnx-community/grounding-dino-tiny-ONNX
- onnx-community/mediapipe_selfie_segmentation
- onnx-community/mediapipe_selfie_segmentation_landscape
- onnx-community/rfdetr_medium-ONNX
- onnx-community/yolov10n
- onnx-models/all-MiniLM-L6-v2-onnx
- optimum/all-MiniLM-L6-v2
- optimum/sbert-all-MiniLM-L6-with-pooler
- or4cl3ai/SoundSlayerAI
- pyannote/overlapped-speech-detection
- pyannote/speaker-diarization
- pyannote/speaker-diarization-3.0
- pyannote/speaker-diarization-3.1
- pyannote/voice-activity-detection
- qualcomm/MediaPipe-Face-Detection
- qualcomm/MediaPipe-Hand-Detection
- qualcomm/MobileSam
- qualcomm/Yolo-X
- reazon-research/reazonspeech-nemo-v2
- software-mansion/SSDlite320-MobileNetV3-Large-ExecuTorch
- thelou1s/yamnet
- third-intelligence/Haas-ja-v1.0
- typhoon-ai/typhoon-asr-realtime

## Models whose size or role changed (131)

- AI4Chem/ChemVLM-8B: edge -> reference (8.08B)
- AIML-TUDA/LlavaGuard-v1.2-7B-OV-hf: edge -> reference (8.03B)
- ATH-MaaS/Ovis2-8B: edge -> reference (8.94B)
- ATH-MaaS/Ovis2.5-9B: edge -> reference (9.17B)
- Alibaba-NLP/gme-Qwen2-VL-7B-Instruct: edge -> reference (8.29B)
- Alibaba-NLP/gte-Qwen2-7B-instruct: edge -> reference (7.61B)
- AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF: reference -> reference (27.00B)
- BAAI/Bunny-v1_1-Llama-3-8B-V: edge -> reference (8.49B)
- BAAI/bge-en-icl: edge -> reference (7.11B)
- BAAI/bge-multilingual-gemma2: edge -> reference (9.24B)
- ByteDance/Sa2VA-Qwen3-VL-4B: edge -> reference (5.06B)
- GeoGPT-Research-Project/GeoEmbedding: edge -> reference (7.11B)
- ICT-TIME-and-Querit/BOOM_4B_v1: edge -> reference (4.02B)
- ICT-TIME-and-Querit/ICT-TIME-and-Querit-embedding-v1: edge -> reference (4.02B)
- JCorners/Ingot-8B-R3: reference -> reference (8.00B)
- KRAFTON/Raon-SpeechChat-9B: edge -> reference (9.70B)
- KaLM-Embedding/KaLM-Reranker-V1-Large-R2: edge -> reference (7.51B)
- Kingsoft-LLM/QZhou-Embedding: edge -> reference (7.07B)
- Kling-Keye-Official/Thyme-RL: edge -> reference (8.29B)
- LCO-Embedding/LCO-Embedding-Omni-7B: edge -> reference (8.93B)
- Linq-AI-Research/Linq-Embed-Mistral: edge -> reference (7.11B)
- NexaAI/OmniNeural-4B: reference -> edge (4.00B)
- OS-Software/Ternary-Bonsai-2-27B-Uncensored-Heretic-GGUF: reference -> reference (27.00B)
- Octen/Octen-Embedding-8B: edge -> reference (7.57B)
- Open-Bee/Bee-8B-RL: edge -> reference (8.68B)
- Open-Bee/Bee-8B-SFT: edge -> reference (8.68B)
- OpenGVLab/InternVL2-8B: edge -> reference (8.08B)
- OpenGVLab/InternVL2-8B-MPO: edge -> reference (8.08B)
- OpenGVLab/InternVL2_5-8B: edge -> reference (8.08B)
- OpenGVLab/InternVL2_5-8B-MPO: edge -> reference (8.08B)
- OpenGVLab/InternVL3-8B-hf: edge -> reference (7.94B)
- OpenGVLab/InternVL3-9B: edge -> reference (9.14B)
- OpenGVLab/InternVL3_5-8B-HF: edge -> reference (8.53B)
- OpenGVLab/InternVL3_5-8B-Instruct: edge -> reference (8.53B)
- OpenGVLab/ScaleCUA-7B: edge -> reference (8.29B)
- OpenMOSS-Team/MOSS-TTS: edge -> reference (8.49B)
- OpenMOSS-Team/MOSS-TTS-v1.5: edge -> reference (8.49B)
- OpenMOSS-Team/MOSS-TTSD-v1.0: edge -> reference (8.36B)
- Qwen/Qwen3-Embedding-8B: edge -> reference (7.57B)
- Qwen/Qwen3-Reranker-8B: edge -> reference (8.19B)
- Qwen/Qwen3-VL-Embedding-8B: edge -> reference (8.14B)
- Qwen/Qwen3-VL-Reranker-8B: edge -> reference (8.77B)
- Qwen/Qwen3Guard-Stream-8B: edge -> reference (7.57B)
- RLHFlow/ArmoRM-Llama3-8B-v0.1: edge -> reference (7.51B)
- Salesforce/SFR-Embedding-2_R: edge -> reference (7.11B)
- Salesforce/SFR-Embedding-Mistral: edge -> reference (7.11B)
- Salesforce/blip2-opt-6.7b: edge -> reference (7.75B)
- Salesforce/blip2-opt-6.7b-coco: edge -> reference (7.75B)
- TIGER-Lab/Mantis-8B-Idefics2: edge -> reference (8.40B)
- UCSC-VLAA/OpenEmbed-9B: edge -> reference (8.39B)
- WePOINTS/POINTS-Qwen-2-5-7B-Chat: edge -> reference (8.25B)
- XiaomiMiMo/MiMo-V2.5-ASR: edge -> reference (7.62B)
- ZJU-AI4H/Hulu-Med-7B: edge -> reference (8.04B)
- ai4bharat/indic-conformer-600m-multilingual: reference -> edge (0.60B)
- allenai/Llama-3.1-Tulu-3-8B-RM: edge -> reference (7.50B)
- allenai/Molmo-7B-D-0924: edge -> reference (8.02B)
- allenai/Molmo-7B-O-0924: edge -> reference (7.67B)
- allenai/Molmo2-ER: edge -> reference (4.85B)
- allenai/Molmo3-8B: edge -> reference (8.70B)
- allenai/MolmoMotion-4B-H3-F30: edge -> reference (4.85B)
- allenai/MolmoPoint-8B: edge -> reference (8.68B)
- allenai/MolmoWeb-4B: edge -> reference (4.85B)
- annamodels/LGAI-Embedding-Preview: edge -> reference (7.11B)
- aoi-ot/VibeVoice-Large: edge -> reference (9.34B)
- bosonai/higgs-audio-v3-8b-stt: edge -> reference (8.91B)
- briaai/RMBG-3.0: edge -> reference (8.13B)
- codefuse-ai/F2LLM-v2-8B: edge -> reference (7.57B)
- facebook/sapiens-seg-1b-torchscript: reference -> edge (1.00B)
- facebook/sapiens2-seg-5b: edge -> reference (5.09B)
- ibm-granite/granite-speech-3.2-8b: edge -> reference (8.48B)
- ibm-granite/granite-speech-3.3-8b: edge -> reference (8.65B)
- inclusionAI/Ming-3.0-asr-tiny: edge -> reference (8.87B)
- inclusionAI/Ming-3.0-audio-tiny: edge -> reference (8.87B)
- inclusionAI/Ming-3.0-tts-tiny: edge -> reference (8.98B)
- inclusionAI/VISTA-9B: edge -> reference (9.41B)
- internlm/JanusCoderV-8B: edge -> reference (8.53B)
- intfloat/e5-mistral-7b-instruct: edge -> reference (7.11B)
- jhu-clsp/rank1-7b: edge -> reference (7.62B)
- kaushikvira/Qwen4-35B-A3B-nvfp4-basalt: reference -> reference (35.00B)
- kugelaudio/kugelaudio-0-open: edge -> reference (9.34B)
- kyutai/moshika-rag-candle-bf16: edge -> reference (8.39B)
- kyutai/personaplex-rl-seamless: edge -> reference (8.37B)
- literal-labs/whittle-9b: reference -> reference (9.00B)
- litert-community/Gemma3-1B-IT: reference -> edge (1.00B)
- litert-community/embeddinggemma-300m: reference -> edge (0.30B)
- liuwenhan/reasonrank-7B: edge -> reference (7.62B)
- llava-hf/llava-onevision-qwen2-7b-ov-hf: edge -> reference (8.03B)
- lmms-lab/LLaVA-OneVision-1.5-8B-Instruct: edge -> reference (8.53B)
- microsoft/Phi-4-multimodal-instruct: edge -> reference (5.57B)
- microsoft/VibeVoice-ASR: edge -> reference (8.67B)
- microsoft/VibeVoice-ASR-Streaming-7B: edge -> reference (8.67B)
- microsoft/llava-med-v1.5-mistral-7b: edge -> reference (7.57B)
- microsoft/paza-Phi-4-multimodal-instruct: edge -> reference (5.57B)
- mihuai/turkish-stt-66m-v2: reference -> edge (0.07B)
- mistralai/Voxtral-Mini-4B-Realtime-2602: edge -> reference (4.43B)
- mistralai/Voxtral-Mini-4B-Realtime-Arabic: edge -> reference (4.43B)
- monkeyslikebananas/Qwen3-VL-8B-NSFW-Caption-V4.5: edge -> reference (8.77B)
- moonshotai/Kimi-Audio-7B-Instruct: edge -> reference (9.77B)
- nomic-ai/nomic-embed-code: edge -> reference (7.07B)
- nvidia/EGM-8B: edge -> reference (8.77B)
- nvidia/Llama-3.1-Nemotron-Nano-VL-8B-V1: edge -> reference (8.72B)
- nvidia/NV-Embed-v2: edge -> reference (7.85B)
- nvidia/Nemotron-3-Embed-8B-BF16: edge -> reference (7.95B)
- nvidia/Nemotron-3.5-Rerank-8B-BF16: edge -> reference (8.38B)
- nvidia/canary-180m-flash: reference -> edge (0.18B)
- nvidia/llama-embed-nemotron-8b: edge -> reference (7.50B)
- nvidia/multitalker-parakeet-streaming-0.6b-v1: reference -> edge (0.60B)
- nvidia/nemotron-labs-unified-asr-0.6b: reference -> edge (0.60B)
- nvidia/parakeet-tdt-0.6b-v2: reference -> edge (0.60B)
- nvidia/parakeet-tdt-1.1b: reference -> edge (1.10B)
- nvidia/parakeet-tdt_ctc-0.6b-ja: reference -> edge (0.60B)
- nvidia/parakeet-tdt_ctc-110m: reference -> edge (0.11B)
- nvidia/parakeet-unified-en-0.6b: reference -> edge (0.60B)
- nvidia/personaplex-7b-v1: edge -> reference (8.37B)
- openbmb/MiniCPM5-15B-A2.5B-LiteRT: reference -> reference (15.00B)
- opencompass/CompassJudger-2-7B-Instruct: edge -> reference (7.62B)
- perplexity-ai/pplx-embed-context-v1-4b: edge -> reference (4.02B)
- perplexity-ai/pplx-embed-v1-4b: edge -> reference (4.02B)
- perplexity-ai/pplx-embed-v2-context-9b: edge -> reference (8.40B)
- perplexity-ai/pplx-embed-v2-late-9b: edge -> reference (8.39B)
- prism-ml/Ternary-Bonsai-2.5-27B-GGUF: reference -> reference (27.00B)
- royokong/e5-v: edge -> reference (8.36B)
- tencent/SongPrep-7B: edge -> reference (7.73B)
- tencent/WeMM-Embedding-9B: edge -> reference (9.41B)
- tencent/WeMM-Embedding-Omni-9B: edge -> reference (9.47B)
- tomaarsen/Qwen3-Reranker-8B-seq-cls: edge -> reference (7.57B)
- unsloth/Qwen3-Embedding-8B: edge -> reference (7.57B)
- vibevoice/VibeVoice-7B: edge -> reference (9.34B)
- xlangai/OpenCUA-7B: edge -> reference (8.29B)
- yifanzhang114/SliME-Llama3-8B: edge -> reference (8.36B)
- yifanzhang114/SliME-vicuna-7B: edge -> reference (7.07B)

## License tier changes (67)

- ATH-MaaS/Ovis1.5-Gemma2-9B: A -> E
- ATH-MaaS/Ovis1.5-Llama3-8B: A -> E
- ATH-MaaS/Ovis1.6-Gemma2-27B: A -> E
- ATH-MaaS/Ovis1.6-Gemma2-9B: A -> E
- ATH-MaaS/Ovis1.6-Llama3.2-3B: A -> E
- Armaggheddon/yolo11-document-layout: A -> C
- BAAI/Bunny-v1_1-Llama-3-8B-V: A -> E
- Enos-123/traffic-accident-detection-yolo11x: A -> C
- FlagAlpha/Llama3-Chinese-8B-Instruct: A -> E
- HuggingFaceM4/Idefics3-8B-Llama3: A -> E
- JackFram/llama-68m: A -> E
- LiAutoAD/Ristretto-3B: A -> D
- Lyte/Llama-3.2-3B-Overthinker: A -> E
- NousResearch/Nous-Hermes-llama-2-7b: A -> E
- OpenGVLab/ScaleCUA-3B: A -> D
- Sheikhaei/llama-3.2-1b-english-persian-translator: A -> E
- Subh775/Threat-Detection-YOLOv8n: A -> C
- TencentARC/t2i-adapter-canny-sdxl-1.0: A -> B
- TencentARC/t2i-adapter-depth-midas-sdxl-1.0: A -> B
- TencentARC/t2i-adapter-lineart-sdxl-1.0: A -> B
- TencentARC/t2i-adapter-openpose-sdxl-1.0: A -> B
- TencentARC/t2i-adapter-sketch-sdxl-1.0: A -> B
- UCLA-AGI/Llama-3-Instruct-8B-SPPO-Iter3: A -> E
- UWGZQ/TRASER: A -> D
- Vchitect/ShotVL-3B: A -> D
- WeiboAI/VibeThinker-3B: A -> D
- XLabs-AI/flux-ip-adapter-v2: A -> D
- Xkev/Llama-3.2V-11B-cot: A -> B
- alien79/F5-TTS-italian: B -> D
- amd/AMD-Llama-135m: A -> E
- bytedance-research/Lance: A -> D
- cais/HarmBench-Llama-2-13b-cls: A -> E
- deepseek-ai/DeepSeek-R1-Distill-Llama-70B: A -> E
- deepseek-ai/DeepSeek-R1-Distill-Llama-8B: A -> E
- distil-labs/distil-home-assistant-functiongemma: A -> E
- dnhkng/RYS-Llama-3.1-8B-Instruct: A -> E
- fdtn-ai/Foundation-Sec-8B: A -> B
- fixie-ai/ultravox-v0_4_1-llama-3_1-8b: A -> E
- fixie-ai/ultravox-v0_5-llama-3_1-8b: A -> E
- fixie-ai/ultravox-v0_5-llama-3_2-1b: A -> E
- fixie-ai/ultravox-v0_5-llama-3_3-70b: A -> E
- fixie-ai/ultravox-v0_6-gemma-3-27b: A -> E
- fixie-ai/ultravox-v0_6-llama-3_1-8b: A -> E
- fixie-ai/ultravox-v0_6-llama-3_3-70b: A -> E
- hanchaow/QTuneVL1_5-3B: A -> D
- hfl/llama-3-chinese-8b-instruct-v2: A -> B
- hfl/llama-3-chinese-8b-instruct-v3: A -> B
- hotocooo/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-DFlash: A -> B
- incoai/Qwen3.8-Flash-Next-DFlash2: A -> B
- kjanh/KhanhTTS-OmniVoice: A -> D
- magenta-community/magenta-realtime-2-small: A -> B
- microsoft/UserLM-8b: A -> B
- mohammedaly22/VoiceTut-TTS: A -> D
- mshojaei77/gemma-3-4b-persian-v0: A -> E
- princeton-nlp/gemma-2-9b-it-SimPO: A -> B
- sentence-transformers/embeddinggemma-300m-medical: A -> B
- sherif1313/Arabic-English-handwritten-OCR-v3: A -> D
- soob3123/amoral-gemma3-4B-v1: A -> E
- squ11z1/Mythos-nano: A -> D
- stephenlzc/dolphin-llama3-zh-cn-uncensored: A -> E
- typhoon-ai/typhoon-ocr-3b: A -> D
- unsloth/gemma-2b: A -> E
- unsloth/llama-2-7b: A -> E
- vicgalle/Configurable-Llama-3-8B-v0.3: A -> E
- vicgalle/Configurable-Llama-3.1-8B-Instruct: A -> E
- xlangai/Jedi-3B-1080p: A -> D
- yasirfaizahmed/license-plate-object-detection: A -> C

## Reference changes (3)

- retrieval.embeddings/mteb_mean/edge: Kingsoft-LLM/QZhou-Embedding (0.759719243902439) -> infgrad/Jasper-Token-Compression-600M (0.7474843170731708)
- retrieval.embeddings/mteb_mean/overall: JCorners/Ingot-8B-R3 (0.7597950975609755) -> Kingsoft-LLM/QZhou-Embedding (0.759719243902439)
- speech.s2s/voicebench/edge: moonshotai/Kimi-Audio-7B-Instruct (0.7691) -> openbmb/MiniCPM-o-2_6 (0.7123)

## Matrix cells that changed, by tier

| Tier | Before | After | Cells |
|---|---|---|---:|
| apple_16g | fits | no | 62 |
| apple_16g | fits | tight | 54 |
| apple_16g | pick changed |  | 1,426 |
| apple_8g | fits | no | 309 |
| apple_8g | fits | tight | 490 |
| apple_8g | pick changed |  | 929 |
| apple_8g | tight | no | 121 |
| cpu_4c_16g | fits | no | 26 |
| cpu_4c_16g | fits | tight | 43 |
| cpu_4c_16g | pick changed |  | 1,379 |
| cpu_4c_8g | fits | no | 489 |
| cpu_4c_8g | fits | tight | 124 |
| cpu_4c_8g | pick changed |  | 718 |
| cpu_4c_8g | tight | no | 162 |
| gpu_16g | fits | no | 21 |
| gpu_16g | fits | tight | 15 |
| gpu_16g | pick changed |  | 2,162 |
| gpu_8g | fits | no | 143 |
| gpu_8g | fits | tight | 671 |
| gpu_8g | pick changed |  | 1,509 |
| gpu_8g | tight | no | 19 |
| jetson_8g | fits | no | 166 |
| jetson_8g | fits | tight | 234 |
| jetson_8g | pick changed |  | 1,262 |
| jetson_8g | tight | no | 29 |
| phone_8g | fits | no | 329 |
| phone_8g | fits | tight | 100 |
| phone_8g | pick changed |  | 705 |
| phone_8g | tight | no | 142 |
| sbc_4g | fits | no | 376 |
| sbc_4g | fits | tight | 134 |
| sbc_4g | pick changed |  | 512 |
| sbc_4g | tight | no | 156 |
| sbc_8g | fits | no | 137 |
| sbc_8g | fits | tight | 109 |
| sbc_8g | pick changed |  | 1,411 |
| sbc_8g | tight | no | 25 |
