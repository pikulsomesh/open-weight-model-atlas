# Limitations

## The catalog

- It covers models on Hugging Face above a popularity bar. Moving the bar changes every share. Adding the small models that score sources list, but we do not, moves coverage from 13.1% to 45.8%.
- Tasks, languages and release dates come from what publishers write. A re-uploaded old model can look new.
- We list at most one file for each compression level and format of a model. Many more exist.

## The scores

- Most come from others, on boards of different age. Several have stopped. A board's own choice of models is not a fair sample.
- "% of the best open model" depends on which larger models were scored. Where none was, 100% means "not tested". [What changes when they are added](findings/larger-models-added/README.md)
- The scored version is often not the one that fits your computer, and the loss from compression is measured for few models.
- Our own tests are short: 500 to 623 items for the tasks we resampled. Models at the top are often tied.
- Our speech and retrieval tests are in English.

## Speed and memory

- Our speeds come from GitHub's hosted computers, which mix several processors. The same model can rank differently on another one.
- Speeds for Macs, graphics cards, phones and small boards are predictions from other people's timings, some from a single model.
- Memory is a calculation, checked on 36 files. It assumes a context of 4,000 tokens, so long documents need more.

## Licenses

License tiers are our reading of the text and not legal advice. On a sample of 50, a second reader gave the same tier to 49. The sample held no share-alike license, so it says nothing about those.

## The analyses

- They describe released models. They are not experiments, so a link with size, date or downloads is not a cause.
- Several questions were asked after seeing part of the data. The pages say which.
- Claude did the coding, the analyses and most of the hand coding. Agreement between two passes shows consistency, not correctness. A check by people is running.
- Small samples: most areas other than language, vision and retrieval have too few scored models for a claim of their own.
