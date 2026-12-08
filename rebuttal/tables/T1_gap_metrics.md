Gap metrics (the best model has no file that fits the 16 GB host). Robust = n >= 20 and >= 5 models above 9B. Lower = only the unquantized file fits; Upper = any published file of >= 3.5 bits fits.

| Sub-area | Metric | n scored | >9B scored | Robust | Best model | Size | Best fitting | Size | Lower % | Upper % | Range-norm. % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| text.chat | IFEval | 193 | 43 | yes | Llama-3.3-70B-Instruct | 71B | Llama-3.1-Tulu-3-8B | 8.0B | 88 | 92 | 91 |
| vision.vqa | MMMU | 121 | 42 | yes | InternVL2_5-78B | 78B | R-4B | 4.8B | 92 | 92 | 90 |
| text.chat | LMArena text | 52 | 26 | yes | GLM-5.2 | 753B | granite-4.2-8b | 8.8B | 53 | 59 | 68 |
| text.coding | BigCodeBench | 41 | 15 | yes | Qwen2.5-Coder-32B-Instruct | 33B | Yi-Coder-9B-Chat | 8.8B | 80 | 84 | 82 |
| text.reasoning | GPQA Diamond | 22 | 18 | yes | GLM-5.2 | 753B | Qwen3-8B | 8.2B | 57 | 62 | 48 |
| text.long_context | RULER 128k | 13 | 5 | small n | Qwen3-235B-A22B | 235B | Qwen2.5-7B-Instruct-1M | 7.6B | 74 | 93 | 93 |
| text.long_context | LongBench v2 | 12 | 10 | small n | GLM-4.5 | 358B | Qwen2.5-7B-Instruct | 7.6B | -- | 71 | 26 |
| video.understanding | Video-MME | 11 | 4 | small n | Keye-VL-1_5-8B | 8.7B | MiniCPM-o-2_6 | 8.7B | -- | 88 | 73 |
| audio.understanding | MMAU v1.5 | 10 | 2 | small n | MiMo-Audio-7B-Instruct | 8.0B | Phi-4-multimodal-instruct | 5.6B | -- | 87 | 52 |
| speech.s2s | VoiceBench | 8 | 3 | small n | Qwen3-Omni-30B-A3B-Thinking | 32B | MiniCPM-o-2_6 | 8.7B | -- | 80 | 47 |
| video.i2v | VBench-I2V | 6 | 3 | small n | Wan2.2-I2V-A14B | 27B | i2vgen-xl | 1.4B | 96 | 96 | 80 |
| vision.ocr_document | DocVQA | 5 | 1 | small n | llava-onevision-qwen2-72b-si | 73B | llava-onevision-qwen2-0.5b-si | 0.9B | 80 | 80 | 7 |
| multimodal.generalist | OmniBench | 3 | 1 | small n | Qwen2.5-Omni-7B | 11B | MiniCPM-o-2_6 | 8.7B | -- | 72 | 31 |
