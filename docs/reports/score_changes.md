# Score changes

| Sub-area | Newly scored (small models) | Changed | Lost |
|---|---:|---:|---:|
| retrieval.embeddings | 41 (36) | 0 | 0 |
| retrieval.reranking | 4 (1) | 2 | 0 |
| speech.asr | 29 (22) | 5 | 0 |
| vision.classification_detection | 17 (17) | 0 | 0 |
| vision.ocr_document | 21 (20) | 0 | 0 |

## Frontier references that changed

- retrieval.reranking / beir8_ndcg10 / commercial: None -> ('Qwen/Qwen3-Reranker-8B', 0.542)
- retrieval.reranking / beir8_ndcg10 / edge: None -> ('perplexity-ai/pplx-decider-flash-v1.3', 0.519)
- retrieval.reranking / beir8_ndcg10 / overall: None -> ('nvidia/Nemotron-3.5-Rerank-8B-BF16', 0.552)
- speech.asr / open_asr_wer / commercial: None -> ('CohereLabs/cohere-transcribe-2.0', 0.049699999999999994)
- speech.asr / open_asr_wer / edge: None -> ('CohereLabs/cohere-transcribe-2.0', 0.049699999999999994)
- speech.asr / open_asr_wer / overall: None -> ('SperoAI/odesa-1-pro', 0.0496)
- vision.classification_detection / coco_box_map / commercial: None -> ('ustc-community/dfine-xlarge-obj2coco', 0.5930669496810907)
- vision.classification_detection / coco_box_map / edge: None -> ('ustc-community/dfine-xlarge-obj2coco', 0.5930669496810907)
- vision.classification_detection / coco_box_map / overall: None -> ('ustc-community/dfine-xlarge-obj2coco', 0.5930669496810907)
- vision.ocr_document / omnidocbench / commercial: None -> ('PaddlePaddle/PaddleOCR-VL-1.8', 0.9743)
- vision.ocr_document / omnidocbench / edge: None -> ('PaddlePaddle/PaddleOCR-VL-1.8', 0.9743)
- vision.ocr_document / omnidocbench / overall: None -> ('PaddlePaddle/PaddleOCR-VL-1.8', 0.9743)

## retrieval.embeddings

- new: `Alibaba-NLP/gte-Qwen2-1.5B-instruct` (edge) None -> 88.45 PUBLISHED
- new: `Alibaba-NLP/gte-Qwen2-7B-instruct` (reference) None -> 93.08 PUBLISHED
- new: `BAAI/bge-base-en-v1.5` (edge) None -> 85.74 PUBLISHED
- new: `BAAI/bge-large-en-v1.5` (edge) None -> 86.73 PUBLISHED
- new: `BAAI/bge-small-en-v1.5` (edge) None -> 84.64 PUBLISHED
- new: `HIT-TMG/KaLM-embedding-multilingual-mini-v1` (edge) None -> 84.41 PUBLISHED
- new: `Jaume/gemma-2b-embeddings` (edge) None -> 49.65 PUBLISHED
- new: `Lajavaness/bilingual-embedding-large` (edge) None -> 83.93 PUBLISHED
- new: `Lajavaness/bilingual-embedding-small` (edge) None -> 78.48 PUBLISHED
- new: `Linq-AI-Research/Linq-Embed-Mistral` (reference) None -> 91.87 PUBLISHED
- new: `NovaSearch/stella_en_1.5B_v5` (edge) None -> 91.38 PUBLISHED
- new: `NovaSearch/stella_en_400M_v5` (edge) None -> 91.34 PUBLISHED
- new: `Salesforce/SFR-Embedding-2_R` (reference) None -> 91.9 PUBLISHED
- new: `Salesforce/SFR-Embedding-Mistral` (reference) None -> 91.23 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-l` (edge) None -> 81.66 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-m` (edge) None -> 80.41 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-m-v1.5` (edge) None -> 80.96 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-m-v2.0` (edge) None -> 82.35 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-s` (edge) None -> 81.07 PUBLISHED
- new: `Snowflake/snowflake-arctic-embed-xs` (edge) None -> 78.67 PUBLISHED
- new: `WhereIsAI/UAE-Large-V1` (edge) None -> 87.4 PUBLISHED
- new: `avsolatorio/GIST-Embedding-v0` (edge) None -> 86.22 PUBLISHED
- new: `avsolatorio/GIST-all-MiniLM-L6-v2` (edge) None -> 81.69 PUBLISHED
- new: `avsolatorio/GIST-large-Embedding-v0` (edge) None -> 87.21 PUBLISHED
- new: `avsolatorio/GIST-small-Embedding-v0` (edge) None -> 85.24 PUBLISHED
- new: `codefuse-ai/F2LLM-v2-80M` (edge) None -> 84.96 PUBLISHED
- new: `dwzhu/e5-base-4k` (edge) None -> 79.4 PUBLISHED
- new: `infgrad/stella-base-en-v2` (edge) None -> 85.43 PUBLISHED
- new: `intfloat/e5-base` (edge) None -> 81.33 PUBLISHED
- new: `intfloat/e5-base-v2` (edge) None -> 82.49 PUBLISHED
- new: `intfloat/e5-large` (edge) None -> 83.1 PUBLISHED
- new: `intfloat/e5-large-v2` (edge) None -> 82.65 PUBLISHED
- new: `intfloat/e5-small` (edge) None -> 79.52 PUBLISHED
- new: `intfloat/e5-small-v2` (edge) None -> 80.72 PUBLISHED
- new: `jinaai/jina-embeddings-v2-base-en` (edge) None -> 60.51 PUBLISHED
- new: `nomic-ai/nomic-embed-text-v1` (edge) None -> 83.72 PUBLISHED
- new: `nomic-ai/nomic-embed-text-v1.5` (edge) None -> 81.87 PUBLISHED
- new: `nvidia/NV-Embed-v2` (reference) None -> 91.89 PUBLISHED
- new: `thenlper/gte-base` (edge) None -> 84.12 PUBLISHED
- new: `thenlper/gte-large` (edge) None -> 85.25 PUBLISHED
- new: `thenlper/gte-small` (edge) None -> 83.21 PUBLISHED

## retrieval.reranking

- new: `Qwen/Qwen3-Reranker-8B` (reference) None -> 98.19 PUBLISHED
- new: `nvidia/Nemotron-3.5-Rerank-8B-BF16` (reference) None -> 100.0 PUBLISHED
- new: `perplexity-ai/pplx-decider-flash-v1.3` (edge) None -> 94.02 PUBLISHED
- new: `perplexity-ai/pplx-decider-v1.3` (reference) None -> 95.83 PUBLISHED
- changed: `BAAI/bge-reranker-v2-m3` (edge) 96.0 -> 92.66 PUBLISHED
- changed: `cross-encoder/ms-marco-MiniLM-L6-v2` (edge) 92.51 -> 88.92 PUBLISHED

## speech.asr

- new: `CohereLabs/cohere-transcribe-2.0` (edge) None -> 99.8 PUBLISHED
- new: `CohereLabs/cohere-transcribe-2.0-nano` (edge) None -> 85.96 PUBLISHED
- new: `FluidVoice-Labs/fluid-speech-pro` (edge) None -> 81.85 PUBLISHED
- new: `Musci-research/Musci-ASR-qwen-1019-hf` (edge) None -> 87.02 PUBLISHED
- new: `OpenLLM-France/Luciole-8B-Audio-1.0` (reference) None -> 56.82 PUBLISHED
- new: `OpenMOSS-Team/MOSS-Transcribe-Diarize` (edge) None -> 71.78 PUBLISHED
- new: `OpenWhispr/ribbon-1` (edge) None -> 83.78 PUBLISHED
- new: `Qwen/Qwen3-ASR-0.6B-hf` (edge) None -> 70.16 PUBLISHED
- new: `Qwen/Qwen3-ASR-1.7B-hf` (edge) None -> 80.65 PUBLISHED
- new: `Reson8/Rumble-2-Flash` (edge) None -> 75.15 PUBLISHED
- new: `SperoAI/odesa-1-pro` (reference) None -> 100.0 PUBLISHED
- new: `TheStageAI/thewhisper-large-v3-turbo` (edge) None -> 87.79 PUBLISHED
- new: `ai-sage/GigaAM-Multilingual-v2` (edge) None -> 66.67 PUBLISHED
- new: `espnet/owsm_ctc_v4_1B` (edge) None -> 53.56 PUBLISHED
- new: `google/gemma-4-E4B-it` (edge) None -> 37.58 PUBLISHED
- new: `ibm-granite/granite-speech-4.1-2b` (edge) None -> 70.55 PUBLISHED
- new: `ibm-granite/granite-speech-5.0-2b` (edge) None -> 74.25 PUBLISHED
- new: `ibm-granite/granite-speech-5.0-470m-turboctc` (edge) None -> 66.94 PUBLISHED
- new: `ibm-granite/granite-speech-5.0-470m-turboctc-nc` (edge) None -> 71.06 PUBLISHED
- new: `ishiki-labs/ishiki-asr-1.0` (reference) None -> 98.8 PUBLISHED
- new: `microsoft/VibeVoice-ASR-HF` (edge) None -> 51.99 PUBLISHED
- new: `mistralai/Voxtral-Mini-4B-Realtime-2602` (reference) None -> 51.03 PUBLISHED
- new: `mistralai/Voxtral-Small-24B-2507` (reference) None -> 66.67 PUBLISHED
- new: `moondream/parakeet-ultra` (edge) None -> 75.61 PUBLISHED
- new: `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` (reference) None -> 80.91 PUBLISHED
- new: `nvidia/nemotron-3.5-asr-streaming-0.6b` (edge) None -> 44.72 PUBLISHED
- new: `nvidia/nemotron-speech-streaming-en-0.6b` (edge) None -> 66.4 PUBLISHED
- new: `oruk/oruk-fourier-2b` (edge) None -> 89.86 PUBLISHED
- new: `salesforce-sovereign-intelligence/SOV-Transcribe-1` (reference) None -> 83.22 PUBLISHED
- changed: `nvidia/canary-1b-v2` (edge) 72.28 -> 65.56 PUBLISHED
- changed: `nvidia/parakeet-tdt-0.6b-v2` (edge) 86.93 -> 79.25 PUBLISHED
- changed: `nvidia/parakeet-tdt-0.6b-v3` (edge) 76.88 -> 73.66 PUBLISHED
- changed: `openai/whisper-large-v3` (edge) 75.57 -> 67.88 PUBLISHED
- changed: `openai/whisper-large-v3-turbo` (edge) 61.86 -> 59.27 PUBLISHED

## vision.classification_detection

- new: `PekingU/rtdetr_r101vd` (edge) None -> 91.59 PUBLISHED
- new: `PekingU/rtdetr_r18vd` (edge) None -> 78.24 PUBLISHED
- new: `PekingU/rtdetr_r34vd` (edge) None -> 82.39 PUBLISHED
- new: `PekingU/rtdetr_r50vd` (edge) None -> 89.46 PUBLISHED
- new: `PekingU/rtdetr_v2_r101vd` (edge) None -> 91.59 PUBLISHED
- new: `PekingU/rtdetr_v2_r18vd` (edge) None -> 81.1 PUBLISHED
- new: `PekingU/rtdetr_v2_r34vd` (edge) None -> 84.16 PUBLISHED
- new: `PekingU/rtdetr_v2_r50vd` (edge) None -> 90.05 PUBLISHED
- new: `Roboflow/rf-detr-base` (edge) None -> 89.86 PUBLISHED
- new: `jameslahm/yolov10n` (edge) None -> 64.11 PUBLISHED
- new: `ustc-community/dfine-large-obj2coco-e25` (edge) None -> 96.54 PUBLISHED
- new: `ustc-community/dfine-medium-coco` (edge) None -> 88.15 PUBLISHED
- new: `ustc-community/dfine-medium-obj2coco` (edge) None -> 92.89 PUBLISHED
- new: `ustc-community/dfine-nano-coco` (edge) None -> 72.17 PUBLISHED
- new: `ustc-community/dfine-small-coco` (edge) None -> 81.8 PUBLISHED
- new: `ustc-community/dfine-xlarge-coco` (edge) None -> 94.03 PUBLISHED
- new: `ustc-community/dfine-xlarge-obj2coco` (edge) None -> 100.0 PUBLISHED

## vision.ocr_document

- new: `ATH-MaaS/OvisOCR2` (edge) None -> 99.01 PUBLISHED
- new: `ATH-MaaS/OvisOCR3` (edge) None -> 99.24 PUBLISHED
- new: `ByteDance/Dolphin-v2` (edge) None -> 91.86 PUBLISHED
- new: `PaddlePaddle/PaddleOCR-VL` (edge) None -> 96.66 PUBLISHED
- new: `PaddlePaddle/PaddleOCR-VL-1.5` (edge) None -> 97.43 PUBLISHED
- new: `PaddlePaddle/PaddleOCR-VL-1.6` (edge) None -> 98.88 PUBLISHED
- new: `PaddlePaddle/PaddleOCR-VL-1.8` (edge) None -> 100.0 PUBLISHED
- new: `Qwen/Qwen3-VL-235B-A22B-Instruct` (reference) None -> 92.15 PUBLISHED
- new: `XingChen-AGI/TeleOCR` (edge) None -> 99.47 PUBLISHED
- new: `baidu/Qianfan-OCR` (edge) None -> 96.38 PUBLISHED
- new: `baidu/Unlimited-OCR` (edge) None -> 96.48 PUBLISHED
- new: `deepseek-ai/DeepSeek-OCR-2` (edge) None -> 92.63 PUBLISHED
- new: `dots-studio/dots.ocr` (edge) None -> 93.16 PUBLISHED
- new: `nanonets/Nanonets-OCR-s` (edge) None -> 85.82 PUBLISHED
- new: `openbmb/MiniCPM-OCR-1.0` (edge) None -> 98.98 PUBLISHED
- new: `opendatalab/MinerU2.5-2509-1.2B` (edge) None -> 95.49 PUBLISHED
- new: `opendatalab/MinerU2.5-Pro-2605-1.2B` (edge) None -> 98.28 PUBLISHED
- new: `tencent/HunyuanOCR` (edge) None -> 92.32 PUBLISHED
- new: `tencent/POINTS-Reader` (edge) None -> 85.57 PUBLISHED
- new: `tencent/Youtu-Parsing-Omni` (edge) None -> 99.67 PUBLISHED
- new: `zai-org/GLM-OCR` (edge) None -> 97.73 PUBLISHED

Models on the 16 GB CPU tier scored at full size only (loss not measured): 52
