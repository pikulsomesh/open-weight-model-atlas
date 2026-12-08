Rank stability of normalized scores under alternative normalizations (S1-S5), from the paper's sensitivity table. S2 = chance floors subtracted.

| Sub-area | Alternative | n | Kendall tau | median |delta| | max |delta| | top-5 kept |
|---|---|---|---|---|---|---|
| text.chat | S1 | 320 | 1.00 | 0.1 | 12.6 | 4/5 |
| text.chat | S3 | 320 | 1.00 | 0.0 | 18.0 | 5/5 |
| text.chat | S5 | 320 | 0.99 | 0.0 | 9.1 | 5/5 |
| text.chat | S4 (-lmarena_text) | 297 | 0.90 | 0.0 | 24.0 | 1/5 |
| text.chat | S4 (-ifeval) | 52 | 0.98 | 7.6 | 24.0 | 4/5 |
| speech.asr | S1 | 58 | 1.00 | 0.4 | 0.7 | 5/5 |
| speech.tts | S1 | 25 | 0.99 | 2.5 | 6.3 | 5/5 |
| speech.tts | S3 | 25 | 0.93 | 5.5 | 17.9 | 5/5 |
| speech.tts | S4 (-tts_intel_wer) | 25 | 0.57 | 25.1 | 36.9 | 3/5 |
| speech.tts | S4 (-tts_utmos) | 25 | 0.89 | 25.1 | 36.9 | 5/5 |
| vision.vqa | S1 | 99 | 1.00 | 1.1 | 1.6 | 5/5 |
| vision.ocr_document | S1 | 4 | 0.91 | 3.6 | 11.3 | 4/5 |
| vision.classification_detection | S1 | 101 | 1.00 | 0.1 | 0.1 | 5/5 |
| vision.segmentation | S1 | 37 | 0.98 | 0.6 | 0.8 | 4/5 |
| imagegen.t2i | S1 | 22 | 0.86 | 1.9 | 13.7 | 4/5 |
| imagegen.t2i | S5 | 22 | 0.98 | 0.0 | 36.4 | 5/5 |
| imagegen.editing | S1 | 4 | 1.00 | 0.6 | 6.1 | 4/5 |
| imagegen.editing | S5 | 4 | 0.60 | 0.0 | 97.7 | 4/5 |
| video.t2v | S1 | 15 | 1.00 | 0.7 | 0.7 | 5/5 |
| video.i2v | S1 | 6 | 0.97 | 2.0 | 2.1 | 5/5 |
| video.understanding | S1 | 4 | 0.91 | 8.5 | 9.3 | 4/5 |
| video.understanding | S2 | 4 | 1.00 | 5.2 | 12.1 | 4/5 |
| retrieval.embeddings | S1 | 96 | 1.00 | 0.0 | 0.0 | 5/5 |
| retrieval.reranking | S1 | 24 | 1.00 | 0.4 | 0.4 | 5/5 |
| audio.music_gen | S1 | 3 | 1.00 | 3.6 | 3.8 | 3/5 |
| audio.understanding | S1 | 3 | 0.82 | 8.8 | 10.0 | 3/5 |
| audio.understanding | S2 | 3 | 1.00 | 5.2 | 10.9 | 3/5 |
