Data built 2026-12-22.

## Definitions and totals

| Count | Number | Meaning | Exact rule | Key in counts.json |
|---|---|---|---|---|
| Models | 6,010 | Different models in the atlas. A model counts once, however many compressed files or tasks it has. | distinct model_id | models |
| Distinct models | 5,794 | Models left after dropping plain copies of another listed model (re-uploads and format conversions). Fine-tunes and merges are different models and stay in. | models minus those whose lineage.json same_as names another listed model; empty until that check is published | distinct_models |
| Small models | 4,303 | Models meant for ordinary computers: up to 4 billion parameters, or up to 10 billion when a version fits a PC with 16 GB of memory. | models with role = edge | small_models |
| Larger comparison models | 1,707 | Models too big for the small set. They only show how close small models get to the best. | models with role = reference | reference_models |
| Quantized files | 10,891 | Compressed versions of small models that you can download. We track at most one file per compression level and format for each model, so many more exist on Hugging Face. | records that are neither original weights nor quant_method = torch_dynamic (a multi-file repository counts once) | quantized_files |
| Models with a quantized file | 1,503 | Small models with at least one compressed version listed. | models with at least one quantized_files record | models_with_quantized_files |
| Load-time 8-bit settings | 1,772 | Models we also list in an 8-bit mode that is made while loading. It is a setting, not a separate download, so it is never counted as a file. | records with quant_method = torch_dynamic | int8_settings |
| Entries | 18,673 | Every row in the data: models + quantized files + load-time 8-bit settings. Do not call this a number of models or files. | records; always models + quantized_files + int8_settings | entries |
| Fit a 16 GB PC | 4,032 | Small models with a version whose estimated memory fits a PC with 16 GB of memory and no graphics card. | small models with a cell on cpu_4c_16g that is fits or tight; versions under 3.5 bits per weight do not count (natively low-bit models excepted) | fit_pc16 |
| Memory need unknown | 207 | Small models whose memory need we could not work out yet. They are not counted as fitting. | small models whose cpu_4c_16g cells are all unknown | memory_unknown |
| Fit a 16 GB PC, with a score | 744 | Small models where a version that fits the PC has a score (its own, or one worked out from a measured compression loss). | small models with a cpu_4c_16g cell that fits and has a norm_score | fit_pc16_scored |
| Scored at full size, loss not measured | 24 | Small models that fit the PC only as a compressed version, and only the original has a score. Nobody has measured how much quality that version loses. | scored models that fit cpu_4c_16g but have no norm_score in any cpu_4c_16g cell | fit_pc16_full_size_only |
| With a quality score | 789 | Small models with a benchmark result the atlas can compare with the best open model for a task. | small models with a norm_score value; every one rests on a PUBLISHED or MEASURED result | scored |
| Score published by others | 631 | The result comes from a paper, model card or leaderboard. | scored models with a PUBLISHED norm_score | scored_published |
| Score measured by us | 160 | We ran the test ourselves. | scored models with a MEASURED norm_score | scored_measured |
| Speed measured by us | 1,854 | Small models we timed on a 4-core computer with 16 GB of memory. | small models with at least one MEASURED speed | speed_measured |
| Versions timed | 2,891 | The same speed tests counted per version (original, quantized file or 8-bit setting) instead of per model. | records with at least one MEASURED speed | speed_measured_entries |
| Speed estimated only | 664 | Small models with a calculated speed and no timing. | small models with a PREDICTED speed and no MEASURED speed | speed_predicted_only |
| Compression loss measured | 11 | Small models where we measured how much quality compression costs. | small models with a MEASURED quality_retained_pct | retention_measured |
| Commercially usable | 3,316 | Small models whose license allows commercial use without share-alike terms (license tier A or B). Not legal advice. | small models whose original weights have license_tier A or B | commercial_ab |
| License not reviewed yet | 440 | Small models whose license is missing, unclear or not read yet. | small models whose original weights have license_tier E | license_unreviewed |
| Publishers | 1,766 | Accounts on Hugging Face that published the models. | distinct account part of model_id | publishers |
| Tasks | 24 | Things a model can be used for, such as chat or speech recognition. A model can be listed under several. | tasks with at least one small model | tasks |

## Small models, step by step

Each row keeps only models that passed every row above it.

| Models that | Left |
|---|---|
| Small models | 4,303 |
| fit a PC with 16 GB of memory | 4,032 |
| have a commercially usable license (license tier A or B) | 3,101 |
| have a quality score for a version that fits | 640 |
| have a speed we measured | 424 |

## By task (small models)

A model can be in several tasks, so rows do not add up to the total.

| Task | Id | Listed | Fit 16 GB PC | License tier A or B | Scored | Published | Measured by us | Score borrowed from | Speed measured |
|---|---|---|---|---|---|---|---|---|---|
| Chat and instruction following | text.chat | 1,354 | 1,243 | 1,129 | 187 | 187 | 0 |  | 598 |
| Reasoning (math and science) | text.reasoning | 14 | 14 | 13 | 13 | 13 | 0 |  | 12 |
| Coding | text.coding | 104 | 100 | 86 | 40 | 40 | 0 |  | 58 |
| Summarization | text.summarization | 921 | 861 | 782 | 182 | 182 | 0 | text.chat | 596 |
| Long context | text.long_context | 17 | 17 | 17 | 17 | 17 | 0 |  | 15 |
| Automatic speech recognition | speech.asr | 356 | 342 | 295 | 83 | 30 | 55 |  | 147 |
| Text-to-speech | speech.tts | 282 | 275 | 166 | 26 | 0 | 26 |  | 19 |
| Speech-to-speech (spoken dialogue) | speech.s2s | 32 | 32 | 23 | 2 | 2 | 0 |  | 1 |
| Voice cloning (zero-shot TTS) | speech.voice_cloning | 55 | 55 | 29 | 7 | 0 | 7 |  | 1 |
| Vision-language models (general VQA) | vision.vqa | 469 | 406 | 393 | 70 | 70 | 0 |  | 196 |
| Visual reasoning | vision.reasoning | 469 | 406 | 393 | 70 | 70 | 0 |  | 196 |
| OCR and document understanding | vision.ocr_document | 532 | 469 | 438 | 96 | 96 | 0 |  | 196 |
| Image classification and object detection | vision.classification_detection | 415 | 415 | 297 | 132 | 132 | 0 |  | 305 |
| Segmentation | vision.segmentation | 143 | 142 | 73 | 35 | 0 | 35 |  | 86 |
| Text-to-image | imagegen.t2i | 171 | 153 | 115 | 14 | 0 | 14 |  | 82 |
| Image editing | imagegen.editing | 27 | 19 | 23 | 2 | 0 | 2 |  | 0 |
| Text-to-video | video.t2v | 41 | 41 | 24 | 8 | 8 | 0 |  | 8 |
| Image-to-video | video.i2v | 25 | 25 | 17 | 1 | 1 | 0 |  | 3 |
| Video understanding | video.understanding | 31 | 30 | 28 | 1 | 1 | 0 |  | 1 |
| Any-to-any generalists | multimodal.generalist | 48 | 42 | 42 | 1 | 1 | 0 |  | 5 |
| Text embeddings | retrieval.embeddings | 554 | 552 | 429 | 148 | 148 | 0 |  | 332 |
| Rerankers | retrieval.reranking | 121 | 120 | 110 | 25 | 0 | 25 |  | 77 |
| Music generation | audio.music_gen | 57 | 45 | 37 | 3 | 0 | 3 |  | 0 |
| Audio understanding | audio.understanding | 108 | 104 | 72 | 2 | 2 | 0 |  | 0 |

## By device (small models)

| Device | Id | Fit | Fit, license tier A or B | Fit and scored | Scored at full size, loss not measured | Memory unknown |
|---|---|---|---|---|---|---|
| Single-board computer, 4 GB RAM | sbc_4g | 2,519 | 1,894 | 456 | 21 | 207 |
| Single-board computer, 8 GB RAM | sbc_8g | 3,749 | 2,908 | 696 | 38 | 207 |
| Smartphone, 8 GB RAM | phone_8g | 1,173 | 973 | 136 | 48 | 63 |
| Embedded GPU module, 8 GB unified memory | jetson_8g | 3,640 | 2,817 | 681 | 39 | 207 |
| 4-core CPU, 8 GB RAM | cpu_4c_8g | 2,836 | 2,157 | 489 | 27 | 207 |
| Apple Silicon, 8 GB unified memory | apple_8g | 3,383 | 2,599 | 636 | 36 | 207 |
| 4-core CPU, 16 GB RAM | cpu_4c_16g | 4,032 | 3,101 | 744 | 24 | 207 |
| Apple Silicon, 16 GB unified memory | apple_16g | 3,977 | 3,061 | 734 | 27 | 207 |
| Consumer GPU, 8 GB VRAM | gpu_8g | 3,763 | 2,916 | 697 | 37 | 207 |
| Consumer GPU, 16 GB VRAM | gpu_16g | 4,050 | 3,117 | 749 | 22 | 207 |

## By license

| Tier | Name | Small models | Small and scored | All models |
|---|---|---|---|---|
| A | Open, commercial use OK | 2,635 | 540 | 3,648 |
| B | Commercial use with conditions | 681 | 142 | 1,015 |
| C | Share-alike (copyleft) | 120 | 9 | 120 |
| D | Research or non-commercial only | 427 | 62 | 568 |
| E | Not yet reviewed | 440 | 36 | 659 |

## By origin

| Kind | Id | Models | Meaning |
|---|---|---|---|
| Originals | original | 3,039 | The publisher names no model it was built on, and we found none. |
| Fine-tunes | finetune | 2,455 | Another model, trained further. |
| Merges | merge | 52 | Two or more models combined into one. |
| Add-ons | adapter | 8 | Work only together with another model, for example adapters, control networks and helpers that speed up a bigger model. |
| Converted or compressed copies | copy | 123 | The same model in another format or a smaller size. |
| Re-uploads | reupload | 99 | The same model, uploaded again under another name. |
| Not known yet | unknown | 234 | We could not tell, or have not checked yet. |

## By size

| Parameters | Models | Small models | Small and scored | Small, speed measured |
|---|---|---|---|---|
| Up to 1B | 2,301 | 2,301 | 432 | 1,016 |
| 1B to 4B | 1,131 | 1,131 | 168 | 395 |
| 4B to 10B | 1,336 | 871 | 189 | 443 |
| 10B to 100B | 1,013 | 0 | 0 | 0 |
| Over 100B | 229 | 0 | 0 | 0 |

## By year the repository was created

| Year | Models | Small models |
|---|---|---|
| 2022 | 289 | 276 |
| 2023 | 695 | 605 |
| 2024 | 1,278 | 952 |
| 2025 | 1,361 | 891 |
| 2026 | 2,053 | 1,247 |
| Unknown | 334 | 332 |

## Quantized files

| Bits per weight | Files |
|---|---|
| Under 3 bits | 3,126 |
| 3 bits | 1,221 |
| 4 bits | 2,785 |
| 5 bits | 1,266 |
| 6 bits | 1,382 |
| 8 bits | 1,111 |

| Method | Files |
|---|---|
| gguf | 10,339 |
| mlx | 390 |
| gptq | 78 |
| awq | 74 |
| ternary | 10 |

## Models that need more than a 16 GB PC

No version fits the 16 GB PC, and a version of at least 3.5 bits fits the bigger machine. A 32 GB machine also runs what a 24 GB machine of the same kind runs, so rows overlap. Not part of the device table above. For 176 more bigger models the memory need is unknown. Data built 2026-12-22.

| Machine | Id | Models | License tier A or B | Scored |
|---|---|---|---|---|
| PC, 24 GB RAM | pc_24g | 382 | 269 | 72 |
| PC, 32 GB RAM | pc_32g | 516 | 357 | 90 |
| Mac, 24 GB memory | apple_24g | 148 | 98 | 28 |
| Mac, 32 GB memory | apple_32g | 429 | 307 | 78 |
| Graphics card, 24 GB | gpu_24g | 470 | 331 | 84 |
| Graphics card, 32 GB | gpu_32g | 578 | 396 | 97 |

## Extra tasks (outside every total above)

111 different models have a published score in these tasks; 101 of them are not in the atlas itself. "Found" means found on Hugging Face above a minimum of downloads and likes, not listed by the atlas. Data built 2026-12-22.

| Task | Id | Found on Hugging Face | Scored | Scored, not in the atlas | Evidence |
|---|---|---|---|---|---|
| Forecasting numbers over time | timeseries.forecast | 93 | 38 | 38 | PUBLISHED |
| Translation | text.translate | 133 | 15 | 8 | PUBLISHED |
| Depth from a photo | vision.depth | 56 | 11 | 11 | PUBLISHED |
| Matching pictures and text | vision.image_text | 151 | 40 | 39 | PUBLISHED |
| Who spoke when | speech.diarize | 32 | 7 | 5 | PUBLISHED |
