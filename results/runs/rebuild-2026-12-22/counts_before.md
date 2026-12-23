Data built 2026-12-22.

## Definitions and totals

| Count | Number | Meaning | Exact rule | Key in counts.json |
|---|---|---|---|---|
| Models | 5,520 | Different models in the atlas. A model counts once, however many compressed files or tasks it has. | distinct model_id | models |
| Distinct models | 5,318 | Models left after dropping plain copies of another listed model (re-uploads and format conversions). Fine-tunes and merges are different models and stay in. | models minus those whose lineage.json same_as names another listed model; empty until that check is published | distinct_models |
| Small models | 4,212 | Models meant for ordinary computers: up to 4 billion parameters, or up to 10 billion when a version fits a PC with 16 GB of memory. | models with role = edge | small_models |
| Larger comparison models | 1,308 | Models too big for the small set. They only show how close small models get to the best. | models with role = reference | reference_models |
| Quantized files | 10,454 | Compressed versions of small models that you can download. We track at most one file per compression level and format for each model, so many more exist on Hugging Face. | records that are neither original weights nor quant_method = torch_dynamic (a multi-file repository counts once) | quantized_files |
| Models with a quantized file | 1,452 | Small models with at least one compressed version listed. | models with at least one quantized_files record | models_with_quantized_files |
| Load-time 8-bit settings | 1,687 | Models we also list in an 8-bit mode that is made while loading. It is a setting, not a separate download, so it is never counted as a file. | records with quant_method = torch_dynamic | int8_settings |
| Entries | 17,661 | Every row in the data: models + quantized files + load-time 8-bit settings. Do not call this a number of models or files. | records; always models + quantized_files + int8_settings | entries |
| Fit a 16 GB PC | 3,953 | Small models with a version whose estimated memory fits a PC with 16 GB of memory and no graphics card. | small models with a cell on cpu_4c_16g that is fits or tight; versions under 3.5 bits per weight do not count (natively low-bit models excepted) | fit_pc16 |
| Memory need unknown | 218 | Small models whose memory need we could not work out yet. They are not counted as fitting. | small models whose cpu_4c_16g cells are all unknown | memory_unknown |
| Fit a 16 GB PC, with a score | 577 | Small models where the version that fits the PC has a score (its own, or one worked out from a measured compression loss). | small models with a cpu_4c_16g cell that fits and has a norm_score | fit_pc16_scored |
| Scored at full size, loss not measured | 32 | Small models that fit the PC only as a compressed version, and only the original has a score. Nobody has measured how much quality that version loses. | scored models that fit cpu_4c_16g but have no norm_score in any cpu_4c_16g cell | fit_pc16_full_size_only |
| With a quality score | 629 | Small models with a benchmark result the atlas can compare with the best open model for a task. | small models with a norm_score value; every one rests on a PUBLISHED or MEASURED result | scored |
| Score published by others | 467 | The result comes from a paper, model card or leaderboard. | scored models with a PUBLISHED norm_score | scored_published |
| Score measured by us | 162 | We ran the test ourselves. | scored models with a MEASURED norm_score | scored_measured |
| Speed measured by us | 1,863 | Small models we timed on a 4-core computer with 16 GB of memory. | small models with at least one MEASURED speed | speed_measured |
| Versions timed | 3,016 | The same speed tests counted per version (original, quantized file or 8-bit setting) instead of per model. | records with at least one MEASURED speed | speed_measured_entries |
| Speed estimated only | 624 | Small models with a calculated speed and no timing. | small models with a PREDICTED speed and no MEASURED speed | speed_predicted_only |
| Compression loss measured | 10 | Small models where we measured how much quality compression costs. | small models with a MEASURED quality_retained_pct | retention_measured |
| Commercially usable | 2,825 | Small models whose license allows commercial use without share-alike terms (license tier A or B). Not legal advice. | small models whose original weights have license_tier A or B | commercial_ab |
| License not reviewed yet | 1,023 | Small models whose license is missing, unclear or not read yet. | small models whose original weights have license_tier E | license_unreviewed |
| Publishers | 1,678 | Accounts on Hugging Face that published the models. | distinct account part of model_id | publishers |
| Tasks | 24 | Things a model can be used for, such as chat or speech recognition. A model can be listed under several. | tasks with at least one small model | tasks |

## Small models, step by step

Each row keeps only models that passed every row above it.

| Models that | Left |
|---|---|
| Small models | 4,212 |
| fit a PC with 16 GB of memory | 3,953 |
| have a commercially usable license (license tier A or B) | 2,670 |
| have a quality score for the version that fits | 432 |
| have a speed we measured | 307 |

## By task (small models)

A model can be in several tasks, so rows do not add up to the total.

| Task | Id | Listed | Fit 16 GB PC | License tier A or B | Scored | Published | Measured by us | Score borrowed from | Speed measured |
|---|---|---|---|---|---|---|---|---|---|
| Chat and instruction following | text.chat | 1,365 | 1,253 | 870 | 173 | 173 | 0 |  | 602 |
| Reasoning (math and science) | text.reasoning | 7 | 7 | 7 | 7 | 7 | 0 |  | 7 |
| Coding | text.coding | 34 | 34 | 22 | 34 | 34 | 0 |  | 29 |
| Summarization | text.summarization | 905 | 842 | 569 | 168 | 168 | 0 | text.chat | 600 |
| Long context | text.long_context | 13 | 13 | 8 | 13 | 13 | 0 |  | 12 |
| Automatic speech recognition | speech.asr | 335 | 322 | 271 | 58 | 0 | 58 |  | 150 |
| Text-to-speech | speech.tts | 238 | 236 | 137 | 24 | 0 | 24 |  | 19 |
| Speech-to-speech (spoken dialogue) | speech.s2s | 49 | 49 | 36 | 2 | 2 | 0 |  | 1 |
| Voice cloning (zero-shot TTS) | speech.voice_cloning | 6 | 6 | 3 | 6 | 0 | 6 |  | 0 |
| Vision-language models (general VQA) | vision.vqa | 445 | 383 | 330 | 63 | 63 | 0 |  | 201 |
| Visual reasoning | vision.reasoning | 445 | 383 | 330 | 63 | 63 | 0 |  | 201 |
| OCR and document understanding | vision.ocr_document | 507 | 445 | 374 | 63 | 63 | 0 |  | 201 |
| Image classification and object detection | vision.classification_detection | 399 | 399 | 304 | 105 | 105 | 0 |  | 306 |
| Segmentation | vision.segmentation | 142 | 141 | 79 | 37 | 0 | 37 |  | 86 |
| Text-to-image | imagegen.t2i | 124 | 119 | 28 | 12 | 0 | 12 |  | 77 |
| Image editing | imagegen.editing | 36 | 34 | 24 | 2 | 0 | 2 |  | 0 |
| Text-to-video | video.t2v | 73 | 72 | 30 | 8 | 8 | 0 |  | 8 |
| Image-to-video | video.i2v | 33 | 28 | 16 | 1 | 1 | 0 |  | 3 |
| Video understanding | video.understanding | 30 | 29 | 25 | 1 | 1 | 0 |  | 1 |
| Any-to-any generalists | multimodal.generalist | 55 | 47 | 45 | 2 | 2 | 0 |  | 5 |
| Text embeddings | retrieval.embeddings | 527 | 525 | 390 | 92 | 92 | 0 |  | 334 |
| Rerankers | retrieval.reranking | 118 | 117 | 102 | 26 | 0 | 26 |  | 77 |
| Music generation | audio.music_gen | 58 | 51 | 21 | 3 | 0 | 3 |  | 0 |
| Audio understanding | audio.understanding | 120 | 106 | 75 | 4 | 4 | 0 |  | 0 |

## By device (small models)

| Device | Id | Fit | Fit, license tier A or B | Fit and scored | Scored at full size, loss not measured | Memory unknown |
|---|---|---|---|---|---|---|
| Single-board computer, 4 GB RAM | sbc_4g | 2,530 | 1,801 | 354 | 15 | 218 |
| Single-board computer, 8 GB RAM | sbc_8g | 3,705 | 2,544 | 545 | 40 | 218 |
| Smartphone, 8 GB RAM | phone_8g | 821 | 581 | 42 | 40 | 49 |
| Embedded GPU module, 8 GB unified memory | jetson_8g | 3,618 | 2,503 | 534 | 40 | 218 |
| 4-core CPU, 8 GB RAM | cpu_4c_8g | 2,843 | 2,018 | 385 | 17 | 218 |
| Apple Silicon, 8 GB unified memory | apple_8g | 3,377 | 2,342 | 508 | 27 | 218 |
| 4-core CPU, 16 GB RAM | cpu_4c_16g | 3,953 | 2,670 | 577 | 32 | 218 |
| Apple Silicon, 16 GB unified memory | apple_16g | 3,914 | 2,651 | 572 | 34 | 218 |
| Consumer GPU, 8 GB VRAM | gpu_8g | 3,710 | 2,546 | 546 | 39 | 218 |
| Consumer GPU, 16 GB VRAM | gpu_16g | 3,962 | 2,675 | 581 | 31 | 218 |

## By license

| Tier | Name | Small models | Small and scored | All models |
|---|---|---|---|---|
| A | Open, commercial use OK | 2,683 | 439 | 3,479 |
| B | Commercial use with conditions | 142 | 25 | 173 |
| C | Share-alike (copyleft) | 68 | 1 | 69 |
| D | Research or non-commercial only | 296 | 37 | 363 |
| E | Not yet reviewed | 1,023 | 127 | 1,436 |

## By origin

| Kind | Id | Models | Meaning |
|---|---|---|---|
| Originals | original | 2,705 | The publisher names no model it was built on, and we found none. |
| Fine-tunes | finetune | 2,224 | Another model, trained further. |
| Merges | merge | 45 | Two or more models combined into one. |
| Add-ons | adapter | 114 | Work only together with another model, for example adapters, control networks and helpers that speed up a bigger model. |
| Converted or compressed copies | copy | 117 | The same model in another format or a smaller size. |
| Re-uploads | reupload | 94 | The same model, uploaded again under another name. |
| Not known yet | unknown | 221 | We could not tell, or have not checked yet. |

## By size

| Parameters | Models | Small models | Small and scored | Small, speed measured |
|---|---|---|---|---|
| Up to 1B | 2,380 | 2,380 | 344 | 1,044 |
| 1B to 4B | 1,076 | 1,076 | 129 | 383 |
| 4B to 10B | 1,260 | 756 | 156 | 436 |
| 10B to 100B | 661 | 0 | 0 | 0 |
| Over 100B | 143 | 0 | 0 | 0 |

## By year the repository was created

| Year | Models | Small models |
|---|---|---|
| 2022 | 575 | 570 |
| 2023 | 619 | 573 |
| 2024 | 1,154 | 901 |
| 2025 | 1,200 | 883 |
| 2026 | 1,972 | 1,285 |

## Quantized files

| Bits per weight | Files |
|---|---|
| Under 3 bits | 2,927 |
| 3 bits | 1,169 |
| 4 bits | 2,698 |
| 5 bits | 1,219 |
| 6 bits | 1,334 |
| 8 bits | 1,107 |

| Method | Files |
|---|---|
| gguf | 9,857 |
| mlx | 412 |
| gptq | 97 |
| awq | 79 |
| ternary | 9 |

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
